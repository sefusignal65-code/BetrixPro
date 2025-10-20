"""
AI-Powered Self-Healing System for BETRIX Bot
Monitors errors, analyzes with AI, and implements automated recovery
"""

import os
import json
import traceback
import asyncio
from datetime import datetime
from typing import Dict, List, Optional
from collections import deque
from queue import Queue
from threading import Thread
from src.ai_service import AIService

class SelfHealingMonitor:
    """AI-powered system that learns from errors and fixes them automatically"""
    
    def __init__(self, max_errors=100):
        self.ai = AIService()
        self.error_history = deque(maxlen=max_errors)
        self.recovery_actions = {}
        self.error_patterns = {}
        self.auto_fix_enabled = True
        self.analysis_queue = Queue()  # Thread-safe queue
        
        # Create event loop for AI analysis
        self.analysis_loop = asyncio.new_event_loop()
        
        # Start background AI analysis thread
        self.analysis_thread = Thread(target=self._run_analysis_loop, daemon=True)
        self.analysis_thread.start()
        
        print("🧠 AI Self-Healing Monitor initialized")
    
    def log_error(self, error_type: str, error_message: str, context: Dict = None) -> None:
        """Log an error and trigger AI analysis"""
        error_entry = {
            "timestamp": datetime.now().isoformat(),
            "type": error_type,
            "message": error_message,
            "context": context or {},
            "traceback": traceback.format_exc()
        }
        
        self.error_history.append(error_entry)
        
        # Analyze and suggest fix if we see repeated errors
        if self._is_recurring_error(error_type):
            # Queue for async AI analysis (thread-safe)
            self.analysis_queue.put(error_entry)
            print(f"📊 Queued error for AI analysis: {error_type}")
    
    def _is_recurring_error(self, error_type: str, threshold: int = 3) -> bool:
        """Check if this error has occurred multiple times recently"""
        recent_errors = [e for e in list(self.error_history)[-10:] if e["type"] == error_type]
        return len(recent_errors) >= threshold
    
    def _run_analysis_loop(self) -> None:
        """Background thread to process AI analysis queue"""
        asyncio.set_event_loop(self.analysis_loop)
        
        async def process_queue():
            while True:
                try:
                    # Get error from thread-safe queue (non-blocking check)
                    if not self.analysis_queue.empty():
                        error_entry = self.analysis_queue.get(block=False)
                        print(f"🤖 Running AI analysis for: {error_entry['type']}")
                        await self._analyze_and_fix(error_entry)
                        self.analysis_queue.task_done()
                    else:
                        await asyncio.sleep(2)  # Check queue every 2 seconds
                except Exception as e:
                    print(f"❌ Error in analysis loop: {e}")
                    import traceback
                    traceback.print_exc()
                    await asyncio.sleep(5)
        
        try:
            self.analysis_loop.run_until_complete(process_queue())
        except Exception as e:
            print(f"❌ Analysis loop crashed: {e}")
        finally:
            self.analysis_loop.close()
    
    async def _analyze_and_fix(self, error_entry: Dict) -> None:
        """Use AI to analyze error and suggest/implement fixes"""
        try:
            # Create diagnostic prompt for AI
            prompt = f"""You are a self-healing AI system for a Telegram betting bot. Analyze this error and suggest a fix:

ERROR TYPE: {error_entry['type']}
ERROR MESSAGE: {error_entry['message']}
CONTEXT: {json.dumps(error_entry['context'], indent=2)}
TRACEBACK: {error_entry['traceback']}

RECENT ERROR HISTORY:
{self._get_recent_error_summary()}

Provide:
1. Root cause analysis
2. Immediate fix (if automatable)
3. Prevention strategy
4. Recovery action code (Python)

Format as JSON:
{{
    "root_cause": "explanation",
    "severity": "critical|high|medium|low",
    "auto_fixable": true/false,
    "fix_description": "what to do",
    "recovery_code": "Python code to fix",
    "prevention": "how to prevent future occurrences"
}}"""

            # Get AI analysis
            response = await self.ai.chat(prompt, persona="expert")
            
            # Parse AI response
            try:
                analysis = json.loads(response)
                
                print(f"\n🤖 AI DIAGNOSIS:")
                print(f"Root Cause: {analysis.get('root_cause')}")
                print(f"Severity: {analysis.get('severity')}")
                print(f"Fix: {analysis.get('fix_description')}")
                
                # Store the fix for future reference
                self.recovery_actions[error_entry['type']] = analysis
                
                # Auto-fix if enabled and safe
                if (self.auto_fix_enabled and 
                    analysis.get('auto_fixable') and 
                    analysis.get('severity') in ['low', 'medium']):
                    
                    self._apply_recovery_action(analysis.get('recovery_code'))
                
            except json.JSONDecodeError:
                print(f"⚠️  AI response wasn't valid JSON: {response}")
                
        except Exception as e:
            print(f"❌ Error in self-healing analysis: {e}")
    
    def _apply_recovery_action(self, recovery_code: str) -> None:
        """Safely execute recovery code suggested by AI"""
        if not recovery_code:
            return
        
        try:
            print(f"🔧 Applying automated fix...")
            # In production, this would have safety sandboxing
            # For now, we log the suggested fix
            print(f"Suggested Recovery Code:\n{recovery_code}")
            
            # TODO: Implement safe code execution sandbox
            # exec(recovery_code, safe_globals, safe_locals)
            
        except Exception as e:
            print(f"❌ Failed to apply recovery action: {e}")
    
    def _get_recent_error_summary(self) -> str:
        """Summarize recent errors for AI context"""
        summary = []
        error_counts = {}
        
        for error in list(self.error_history)[-20:]:
            error_type = error['type']
            error_counts[error_type] = error_counts.get(error_type, 0) + 1
        
        for error_type, count in error_counts.items():
            summary.append(f"- {error_type}: {count} occurrences")
        
        return "\n".join(summary) if summary else "No recent errors"
    
    def get_health_report(self) -> Dict:
        """Generate health report with AI insights"""
        total_errors = len(self.error_history)
        recent_errors = list(self.error_history)[-10:]
        
        # Calculate error rate
        if recent_errors:
            time_span = (datetime.fromisoformat(recent_errors[-1]['timestamp']) - 
                        datetime.fromisoformat(recent_errors[0]['timestamp'])).total_seconds()
            error_rate = len(recent_errors) / max(time_span / 60, 1)  # errors per minute
        else:
            error_rate = 0
        
        return {
            "status": "healthy" if total_errors < 10 else "degraded" if total_errors < 50 else "critical",
            "total_errors": total_errors,
            "recent_error_rate": round(error_rate, 2),
            "error_types": list(set(e['type'] for e in recent_errors)),
            "known_fixes": len(self.recovery_actions),
            "auto_healing_enabled": self.auto_fix_enabled
        }
    
    def get_error_analytics(self) -> Dict:
        """AI-powered analytics on error patterns"""
        if not self.error_history:
            return {"message": "No errors logged"}
        
        error_types = {}
        for error in self.error_history:
            error_type = error['type']
            if error_type not in error_types:
                error_types[error_type] = {
                    "count": 0,
                    "first_seen": error['timestamp'],
                    "last_seen": error['timestamp'],
                    "has_fix": error_type in self.recovery_actions
                }
            
            error_types[error_type]["count"] += 1
            error_types[error_type]["last_seen"] = error['timestamp']
        
        return {
            "total_unique_errors": len(error_types),
            "error_breakdown": error_types,
            "auto_fixes_available": len(self.recovery_actions),
            "recommendation": self._get_ai_recommendation(error_types)
        }
    
    def _get_ai_recommendation(self, error_types: Dict) -> str:
        """Get AI recommendation based on error patterns"""
        if not error_types:
            return "System healthy - no errors detected"
        
        most_common = max(error_types.items(), key=lambda x: x[1]['count'])
        
        if most_common[1]['count'] > 10:
            return f"Critical: '{most_common[0]}' occurring frequently ({most_common[1]['count']} times). Immediate investigation needed."
        elif most_common[1]['count'] > 5:
            return f"Warning: '{most_common[0]}' recurring. Monitor closely."
        else:
            return "System stable - minor errors within normal range"


# Global instance
self_healing_monitor = SelfHealingMonitor()
