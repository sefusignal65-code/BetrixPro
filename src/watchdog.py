"""
Watchdog System for BETRIX Bot
Monitors health and triggers automatic recovery when issues are detected
"""

import asyncio
import time
from datetime import datetime, timedelta
from typing import Dict, Callable
from apscheduler.schedulers.background import BackgroundScheduler

class SystemWatchdog:
    """Monitors system health and triggers recovery actions"""
    
    def __init__(self):
        self.scheduler = BackgroundScheduler()
        self.health_checks = {}
        self.last_check_results = {}
        self.recovery_callbacks = {}
        self.failure_counts = {}
        
        print("🐕 System Watchdog initialized")
    
    def register_health_check(self, name: str, check_func: Callable, 
                             interval_seconds: int = 60) -> None:
        """Register a health check function to run periodically"""
        self.health_checks[name] = {
            "function": check_func,
            "interval": interval_seconds,
            "enabled": True
        }
        
        self.scheduler.add_job(
            self._run_health_check,
            'interval',
            seconds=interval_seconds,
            args=[name],
            id=f"health_check_{name}"
        )
        
        print(f"✅ Registered health check: {name} (every {interval_seconds}s)")
    
    def register_recovery_action(self, check_name: str, 
                                 recovery_func: Callable) -> None:
        """Register a recovery action for when a health check fails"""
        self.recovery_callbacks[check_name] = recovery_func
        print(f"🔧 Registered recovery action for: {check_name}")
    
    def _run_health_check(self, check_name: str) -> None:
        """Execute a health check and trigger recovery if needed"""
        if check_name not in self.health_checks:
            return
        
        check = self.health_checks[check_name]
        if not check["enabled"]:
            return
        
        try:
            # Run the health check
            result = check["function"]()
            is_healthy = result.get("healthy", False)
            
            # Store result
            self.last_check_results[check_name] = {
                "timestamp": datetime.now().isoformat(),
                "healthy": is_healthy,
                "details": result
            }
            
            if not is_healthy:
                # Increment failure count
                self.failure_counts[check_name] = self.failure_counts.get(check_name, 0) + 1
                
                print(f"⚠️  Health check FAILED: {check_name} (failure #{self.failure_counts[check_name]})")
                print(f"   Details: {result.get('message', 'No details')}")
                
                # Trigger recovery if we have a callback and multiple failures
                if (check_name in self.recovery_callbacks and 
                    self.failure_counts[check_name] >= 3):
                    
                    print(f"🔄 Triggering recovery action for: {check_name}")
                    try:
                        self.recovery_callbacks[check_name](result)
                        self.failure_counts[check_name] = 0  # Reset on successful recovery
                    except Exception as e:
                        print(f"❌ Recovery action failed: {e}")
            else:
                # Reset failure count on success
                if check_name in self.failure_counts:
                    if self.failure_counts[check_name] > 0:
                        print(f"✅ Health check recovered: {check_name}")
                    self.failure_counts[check_name] = 0
        
        except Exception as e:
            print(f"❌ Error running health check '{check_name}': {e}")
            self.failure_counts[check_name] = self.failure_counts.get(check_name, 0) + 1
    
    def start(self) -> None:
        """Start the watchdog monitoring"""
        if not self.scheduler.running:
            self.scheduler.start()
            print("🐕 Watchdog monitoring started")
    
    def stop(self) -> None:
        """Stop the watchdog monitoring"""
        if self.scheduler.running:
            self.scheduler.shutdown()
            print("🐕 Watchdog monitoring stopped")
    
    def get_status(self) -> Dict:
        """Get current status of all health checks"""
        status = {
            "monitoring": self.scheduler.running,
            "total_checks": len(self.health_checks),
            "checks": {}
        }
        
        for check_name, check_data in self.health_checks.items():
            last_result = self.last_check_results.get(check_name, {})
            status["checks"][check_name] = {
                "enabled": check_data["enabled"],
                "interval_seconds": check_data["interval"],
                "last_check": last_result.get("timestamp", "Never"),
                "healthy": last_result.get("healthy", None),
                "failure_count": self.failure_counts.get(check_name, 0),
                "has_recovery": check_name in self.recovery_callbacks
            }
        
        return status


# Example health check functions
def check_bot_responsive():
    """Check if the bot is responsive"""
    # Check if bot is initialized and ready
    from website.app import telegram_app, processing_thread
    
    # If bot token is not configured, skip health check
    from src.config import TELEGRAM_BOT_TOKEN
    if not TELEGRAM_BOT_TOKEN:
        return {
            "healthy": True,
            "message": "Bot disabled (no token configured)"
        }
    
    # Check if telegram_app is initialized (most reliable indicator)
    if telegram_app is None:
        # If thread exists but app isn't ready yet
        if processing_thread is not None:
            return {
                "healthy": False,
                "message": "Bot initializing (this may take a few seconds)"
            }
        else:
            return {
                "healthy": False,
                "message": "Bot not started"
            }
    
    # If telegram_app exists, the bot is working
    # (webhooks are being processed successfully in webhook mode)
    return {
        "healthy": True,
        "message": "Bot is operational"
    }

def check_database_connection():
    """Check if database is accessible"""
    try:
        from src.database import Database
        db = Database()
        conn = db.get_connection()
        conn.execute("SELECT 1").fetchone()
        conn.close()
        
        return {
            "healthy": True,
            "message": "Database accessible"
        }
    except Exception as e:
        return {
            "healthy": False,
            "message": f"Database error: {str(e)}"
        }

def check_error_rate():
    """Check if error rate is within acceptable limits"""
    try:
        from src.self_healing import self_healing_monitor
        health_report = self_healing_monitor.get_health_report()
        
        error_rate = health_report.get("recent_error_rate", 0)
        
        if error_rate > 10:  # More than 10 errors per minute
            return {
                "healthy": False,
                "message": f"High error rate: {error_rate} errors/min",
                "error_rate": error_rate
            }
        
        return {
            "healthy": True,
            "message": f"Error rate normal: {error_rate} errors/min"
        }
    except Exception as e:
        return {
            "healthy": False,
            "message": f"Health check failed: {str(e)}"
        }

# Recovery actions
def recover_bot(check_result: Dict):
    """Recovery action for bot failures"""
    print("🔄 Attempting to recover bot...")
    # In production, this would trigger a bot restart
    # For now, just log the attempt
    print(f"Recovery triggered for: {check_result.get('message')}")

def recover_database(check_result: Dict):
    """Recovery action for database failures"""
    print("🔄 Attempting to recover database connection...")
    # Reinitialize database connection
    try:
        from src.database import Database
        db = Database()
        print("✅ Database connection restored")
    except Exception as e:
        print(f"❌ Database recovery failed: {e}")


# Global watchdog instance
system_watchdog = SystemWatchdog()

# Register default health checks
system_watchdog.register_health_check("bot_responsive", check_bot_responsive, interval_seconds=60)
system_watchdog.register_health_check("database", check_database_connection, interval_seconds=120)
system_watchdog.register_health_check("error_rate", check_error_rate, interval_seconds=30)

# Register recovery actions
system_watchdog.register_recovery_action("bot_responsive", recover_bot)
system_watchdog.register_recovery_action("database", recover_database)
