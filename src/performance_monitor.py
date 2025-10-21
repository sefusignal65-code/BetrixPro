"""
BETRIX Performance Monitoring Dashboard
Real-time API metrics, latency tracking, and system health indicators
Addresses: Lack of granular performance metrics, transparency gaps
"""

from datetime import datetime, timedelta
from typing import Dict, List, Optional
import time

class PerformanceMonitor:
    """Comprehensive performance monitoring and metrics tracking"""
    
    def __init__(self, db):
        self.db = db
        self.init_monitoring_tables()
        self.request_cache = {}
    
    def init_monitoring_tables(self):
        """Initialize performance monitoring tables"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS api_metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                endpoint TEXT,
                method TEXT,
                response_time_ms REAL,
                status_code INTEGER,
                timestamp TEXT,
                user_id INTEGER,
                error_message TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS system_health (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                cpu_usage REAL,
                memory_usage REAL,
                active_users INTEGER,
                requests_per_second REAL,
                error_rate REAL,
                avg_response_time REAL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS integration_status (
                provider TEXT PRIMARY KEY,
                status TEXT DEFAULT 'operational',
                last_check TEXT,
                response_time_ms REAL,
                success_rate REAL,
                last_failure_time TEXT,
                failure_count INTEGER DEFAULT 0
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS performance_alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                alert_type TEXT,
                severity TEXT,
                message TEXT,
                timestamp TEXT,
                resolved INTEGER DEFAULT 0,
                resolution_time TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def log_api_request(self, endpoint: str, method: str, response_time_ms: float,
                       status_code: int, user_id: Optional[int] = None, 
                       error: Optional[str] = None) -> None:
        """Log API request metrics"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        
        cursor.execute('''
            INSERT INTO api_metrics 
            (endpoint, method, response_time_ms, status_code, timestamp, user_id, error_message)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (endpoint, method, response_time_ms, status_code, now, user_id, error))
        
        conn.commit()
        conn.close()
        
        # Check for performance issues
        if response_time_ms > 1000:  # > 1 second
            self.create_alert('high_latency', 'warning',
                f'{endpoint} responded in {response_time_ms:.0f}ms')
        
        if status_code >= 500:
            self.create_alert('server_error', 'critical',
                f'{endpoint} returned status {status_code}')
    
    def get_endpoint_stats(self, endpoint: str, hours: int = 24) -> Dict:
        """Get detailed statistics for an endpoint"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        since = (datetime.now() - timedelta(hours=hours)).isoformat()
        
        cursor.execute('''
            SELECT 
                COUNT(*) as total_requests,
                AVG(response_time_ms) as avg_response_time,
                MIN(response_time_ms) as min_response_time,
                MAX(response_time_ms) as max_response_time,
                SUM(CASE WHEN status_code >= 400 THEN 1 ELSE 0 END) as error_count
            FROM api_metrics
            WHERE endpoint = ? AND timestamp > ?
        ''', (endpoint, since))
        
        row = cursor.fetchone()
        
        # Calculate percentiles (simplified)
        cursor.execute('''
            SELECT response_time_ms 
            FROM api_metrics 
            WHERE endpoint = ? AND timestamp > ?
            ORDER BY response_time_ms
        ''', (endpoint, since))
        
        response_times = [r[0] for r in cursor.fetchall()]
        conn.close()
        
        if not response_times:
            return {
                'total_requests': 0,
                'avg_response_time': 0,
                'min_response_time': 0,
                'max_response_time': 0,
                'error_count': 0,
                'error_rate': 0,
                'p95': 0,
                'p99': 0
            }
        
        total = row[0]
        p95_index = int(len(response_times) * 0.95)
        p99_index = int(len(response_times) * 0.99)
        
        return {
            'total_requests': total,
            'avg_response_time': round(row[1], 2),
            'min_response_time': round(row[2], 2),
            'max_response_time': round(row[3], 2),
            'error_count': row[4],
            'error_rate': round((row[4] / total * 100), 2) if total > 0 else 0,
            'p95': round(response_times[p95_index], 2) if p95_index < len(response_times) else 0,
            'p99': round(response_times[p99_index], 2) if p99_index < len(response_times) else 0
        }
    
    def get_system_health(self) -> Dict:
        """Get current system health status"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Get metrics from last 5 minutes
        since = (datetime.now() - timedelta(minutes=5)).isoformat()
        
        cursor.execute('''
            SELECT 
                COUNT(*) as request_count,
                AVG(response_time_ms) as avg_response_time,
                SUM(CASE WHEN status_code >= 400 THEN 1 ELSE 0 END) as error_count
            FROM api_metrics
            WHERE timestamp > ?
        ''', (since,))
        
        row = cursor.fetchone()
        
        requests_per_second = row[0] / 300 if row[0] else 0  # 5 minutes = 300 seconds
        error_rate = (row[2] / row[0] * 100) if row[0] > 0 else 0
        
        cursor.execute('''
            SELECT COUNT(DISTINCT user_id)
            FROM api_metrics
            WHERE timestamp > ? AND user_id IS NOT NULL
        ''', (since,))
        
        active_users = cursor.fetchone()[0]
        
        conn.close()
        
        # Determine overall health
        health_status = 'operational'
        if error_rate > 5:
            health_status = 'degraded'
        if error_rate > 10 or row[1] > 1000:
            health_status = 'critical'
        
        return {
            'status': health_status,
            'requests_per_second': round(requests_per_second, 2),
            'avg_response_time': round(row[1], 2) if row[1] else 0,
            'error_rate': round(error_rate, 2),
            'active_users': active_users,
            'timestamp': datetime.now().isoformat()
        }
    
    def update_integration_status(self, provider: str, status: str, 
                                  response_time: Optional[float] = None,
                                  success: bool = True) -> None:
        """Update third-party integration status"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        
        if success:
            cursor.execute('''
                INSERT INTO integration_status 
                (provider, status, last_check, response_time_ms, success_rate)
                VALUES (?, ?, ?, ?, 100.0)
                ON CONFLICT(provider) DO UPDATE SET
                    status = ?,
                    last_check = ?,
                    response_time_ms = ?,
                    success_rate = CASE 
                        WHEN success_rate IS NULL THEN 100.0
                        ELSE (success_rate * 0.9) + 10.0
                    END
            ''', (provider, status, now, response_time, status, now, response_time))
        else:
            cursor.execute('''
                UPDATE integration_status 
                SET status = ?,
                    last_check = ?,
                    last_failure_time = ?,
                    failure_count = failure_count + 1,
                    success_rate = CASE 
                        WHEN success_rate IS NULL THEN 0.0
                        ELSE success_rate * 0.9
                    END
                WHERE provider = ?
            ''', (status, now, now, provider))
            
            # Create alert for integration failure
            self.create_alert('integration_failure', 'high',
                f'{provider} integration is {status}')
        
        conn.commit()
        conn.close()
    
    def get_integration_health(self) -> Dict:
        """Get status of all integrations"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT provider, status, last_check, response_time_ms, 
                   success_rate, last_failure_time, failure_count
            FROM integration_status
        ''')
        
        integrations = {}
        for row in cursor.fetchall():
            provider = row[0]
            integrations[provider] = {
                'status': row[1],
                'last_check': row[2],
                'response_time_ms': row[3],
                'success_rate': round(row[4], 2) if row[4] else 0,
                'last_failure': row[5],
                'failure_count': row[6]
            }
        
        conn.close()
        return integrations
    
    def create_alert(self, alert_type: str, severity: str, message: str) -> None:
        """Create performance alert"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        
        cursor.execute('''
            INSERT INTO performance_alerts 
            (alert_type, severity, message, timestamp)
            VALUES (?, ?, ?, ?)
        ''', (alert_type, severity, message, now))
        
        conn.commit()
        conn.close()
    
    def get_active_alerts(self) -> List[Dict]:
        """Get unresolved performance alerts"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, alert_type, severity, message, timestamp
            FROM performance_alerts 
            WHERE resolved = 0
            ORDER BY timestamp DESC
            LIMIT 20
        ''', ())
        
        alerts = []
        for row in cursor.fetchall():
            alerts.append({
                'id': row[0],
                'type': row[1],
                'severity': row[2],
                'message': row[3],
                'timestamp': row[4]
            })
        
        conn.close()
        return alerts
    
    def get_performance_dashboard(self) -> str:
        """Generate performance dashboard summary"""
        health = self.get_system_health()
        integrations = self.get_integration_health()
        alerts = self.get_active_alerts()
        
        # Status emoji
        status_emoji = {
            'operational': '✅',
            'degraded': '⚠️',
            'critical': '🔴'
        }
        
        dashboard = "📊 **BETRIX Performance Dashboard**\n\n"
        
        # System Health
        dashboard += f"{status_emoji.get(health['status'], '🔵')} **System Status:** {health['status'].upper()}\n\n"
        dashboard += f"⚡ **Requests/sec:** {health['requests_per_second']}\n"
        dashboard += f"⏱️ **Avg Response Time:** {health['avg_response_time']}ms\n"
        dashboard += f"❌ **Error Rate:** {health['error_rate']}%\n"
        dashboard += f"👥 **Active Users:** {health['active_users']}\n\n"
        
        # Integration Status
        if integrations:
            dashboard += "🔗 **Integration Health:**\n"
            for provider, status in integrations.items():
                emoji = status_emoji.get(status['status'], '🔵')
                dashboard += f"{emoji} {provider}: {status['status']} "
                if status['response_time_ms']:
                    dashboard += f"({status['response_time_ms']:.0f}ms)\n"
                else:
                    dashboard += "\n"
            dashboard += "\n"
        
        # Active Alerts
        if alerts:
            dashboard += f"⚠️ **Active Alerts:** {len(alerts)}\n"
            for alert in alerts[:3]:
                severity_emoji = {'low': '🟢', 'warning': '🟡', 'high': '🟠', 'critical': '🔴'}
                dashboard += f"{severity_emoji.get(alert['severity'], '⚪')} {alert['message']}\n"
        
        return dashboard
    
    def get_latency_percentiles(self, hours: int = 24) -> Dict:
        """Get latency percentiles for all endpoints"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        since = (datetime.now() - timedelta(hours=hours)).isoformat()
        
        cursor.execute('''
            SELECT DISTINCT endpoint FROM api_metrics 
            WHERE timestamp > ?
        ''', (since,))
        
        endpoints = [row[0] for row in cursor.fetchall()]
        conn.close()
        
        results = {}
        for endpoint in endpoints:
            stats = self.get_endpoint_stats(endpoint, hours)
            results[endpoint] = {
                'avg': stats['avg_response_time'],
                'p95': stats['p95'],
                'p99': stats['p99'],
                'requests': stats['total_requests'],
                'error_rate': stats['error_rate']
            }
        
        return results
