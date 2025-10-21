"""
BETRIX Support Ticket System
Auto-escalation, real-time updates, and comprehensive ticket tracking
Addresses: Support delays, lack of transparency, user frustration
"""

from datetime import datetime, timedelta
from typing import Dict, List, Optional
from enum import Enum

class TicketPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

class TicketStatus(Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    WAITING_USER = "waiting_user_response"
    WAITING_INTERNAL = "waiting_internal"
    RESOLVED = "resolved"
    CLOSED = "closed"

class TicketCategory(Enum):
    WITHDRAWAL = "withdrawal"
    KYC = "kyc_verification"
    DEPOSIT = "deposit"
    TECHNICAL = "technical_issue"
    ACCOUNT = "account_issue"
    GENERAL = "general_inquiry"

class SupportSystem:
    """Comprehensive support ticket management with auto-escalation"""
    
    def __init__(self, db):
        self.db = db
        self.init_support_tables()
        
        # Auto-escalation thresholds (in hours)
        self.escalation_thresholds = {
            TicketPriority.URGENT.value: 1,
            TicketPriority.HIGH.value: 4,
            TicketPriority.MEDIUM.value: 24,
            TicketPriority.LOW.value: 48
        }
    
    def init_support_tables(self):
        """Initialize support system tables"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS support_tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                category TEXT,
                priority TEXT DEFAULT 'medium',
                status TEXT DEFAULT 'open',
                subject TEXT,
                description TEXT,
                created_date TEXT,
                last_update TEXT,
                resolved_date TEXT,
                assigned_agent TEXT,
                escalation_level INTEGER DEFAULT 0,
                response_count INTEGER DEFAULT 0,
                user_satisfaction_score INTEGER
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ticket_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ticket_id INTEGER NOT NULL,
                sender_type TEXT,
                sender_name TEXT,
                message TEXT,
                timestamp TEXT,
                attachments TEXT,
                FOREIGN KEY (ticket_id) REFERENCES support_tickets(id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ticket_timeline (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ticket_id INTEGER NOT NULL,
                event_type TEXT,
                event_description TEXT,
                timestamp TEXT,
                FOREIGN KEY (ticket_id) REFERENCES support_tickets(id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS support_analytics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT,
                total_tickets INTEGER DEFAULT 0,
                tickets_opened INTEGER DEFAULT 0,
                tickets_closed INTEGER DEFAULT 0,
                avg_response_time REAL,
                avg_resolution_time REAL,
                satisfaction_score REAL
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def create_ticket(self, user_id: int, category: str, subject: str, 
                     description: str, priority: str = 'medium') -> int:
        """Create new support ticket"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        
        cursor.execute('''
            INSERT INTO support_tickets 
            (user_id, category, priority, status, subject, description, 
             created_date, last_update)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (user_id, category, priority, 'open', subject, description, now, now))
        
        ticket_id = cursor.lastrowid
        
        cursor.execute('''
            INSERT INTO ticket_timeline 
            (ticket_id, event_type, event_description, timestamp)
            VALUES (?, ?, ?, ?)
        ''', (ticket_id, 'created', f'Ticket created: {subject}', now))
        
        conn.commit()
        conn.close()
        
        return ticket_id
    
    def add_message(self, ticket_id: int, sender_type: str, sender_name: str, 
                   message: str) -> None:
        """Add message to ticket"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        
        cursor.execute('''
            INSERT INTO ticket_messages 
            (ticket_id, sender_type, sender_name, message, timestamp)
            VALUES (?, ?, ?, ?, ?)
        ''', (ticket_id, sender_type, sender_name, message, now))
        
        cursor.execute('''
            UPDATE support_tickets 
            SET last_update = ?, response_count = response_count + 1
            WHERE id = ?
        ''', (now, ticket_id))
        
        cursor.execute('''
            INSERT INTO ticket_timeline 
            (ticket_id, event_type, event_description, timestamp)
            VALUES (?, ?, ?, ?)
        ''', (ticket_id, 'message_added', f'{sender_type} replied', now))
        
        conn.commit()
        conn.close()
    
    def update_ticket_status(self, ticket_id: int, new_status: str, 
                            note: Optional[str] = None) -> None:
        """Update ticket status"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        updates = {'status': new_status, 'last_update': now}
        
        if new_status in ['resolved', 'closed']:
            updates['resolved_date'] = now
        
        set_clause = ', '.join([f"{k} = ?" for k in updates.keys()])
        values = list(updates.values()) + [ticket_id]
        
        cursor.execute(f'''
            UPDATE support_tickets 
            SET {set_clause}
            WHERE id = ?
        ''', values)
        
        event_desc = f'Status changed to: {new_status}'
        if note:
            event_desc += f' - {note}'
        
        cursor.execute('''
            INSERT INTO ticket_timeline 
            (ticket_id, event_type, event_description, timestamp)
            VALUES (?, ?, ?, ?)
        ''', (ticket_id, 'status_change', event_desc, now))
        
        conn.commit()
        conn.close()
    
    def assign_agent(self, ticket_id: int, agent_name: str) -> None:
        """Assign ticket to support agent"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        
        cursor.execute('''
            UPDATE support_tickets 
            SET assigned_agent = ?, last_update = ?
            WHERE id = ?
        ''', (agent_name, now, ticket_id))
        
        cursor.execute('''
            INSERT INTO ticket_timeline 
            (ticket_id, event_type, event_description, timestamp)
            VALUES (?, ?, ?, ?)
        ''', (ticket_id, 'assigned', f'Assigned to: {agent_name}', now))
        
        conn.commit()
        conn.close()
    
    def escalate_ticket(self, ticket_id: int, reason: str) -> None:
        """Escalate ticket to higher support tier"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now().isoformat()
        
        cursor.execute('''
            UPDATE support_tickets 
            SET escalation_level = escalation_level + 1, 
                priority = 'high',
                last_update = ?
            WHERE id = ?
        ''', (now, ticket_id))
        
        cursor.execute('''
            INSERT INTO ticket_timeline 
            (ticket_id, event_type, event_description, timestamp)
            VALUES (?, ?, ?, ?)
        ''', (ticket_id, 'escalated', f'Escalated: {reason}', now))
        
        conn.commit()
        conn.close()
    
    def check_auto_escalation(self) -> List[int]:
        """Check for tickets that need auto-escalation"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        now = datetime.now()
        escalated_tickets = []
        
        cursor.execute('''
            SELECT id, priority, created_date, last_update
            FROM support_tickets 
            WHERE status NOT IN ('resolved', 'closed')
        ''')
        
        for row in cursor.fetchall():
            ticket_id = row[0]
            priority = row[1]
            created_date = datetime.fromisoformat(row[2])
            last_update = datetime.fromisoformat(row[3])
            
            hours_since_update = (now - last_update).total_seconds() / 3600
            threshold = self.escalation_thresholds.get(priority, 24)
            
            if hours_since_update >= threshold:
                self.escalate_ticket(ticket_id, 
                    f'Auto-escalated after {int(hours_since_update)} hours without update')
                escalated_tickets.append(ticket_id)
        
        conn.close()
        return escalated_tickets
    
    def get_ticket_details(self, ticket_id: int) -> Optional[Dict]:
        """Get comprehensive ticket information"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM support_tickets WHERE id = ?', (ticket_id,))
        ticket = cursor.fetchone()
        
        if not ticket:
            conn.close()
            return None
        
        cursor.execute('''
            SELECT sender_type, sender_name, message, timestamp
            FROM ticket_messages 
            WHERE ticket_id = ?
            ORDER BY timestamp ASC
        ''', (ticket_id,))
        messages = cursor.fetchall()
        
        cursor.execute('''
            SELECT event_type, event_description, timestamp
            FROM ticket_timeline 
            WHERE ticket_id = ?
            ORDER BY timestamp ASC
        ''', (ticket_id,))
        timeline = cursor.fetchall()
        
        conn.close()
        
        return {
            'id': ticket[0],
            'category': ticket[2],
            'priority': ticket[3],
            'status': ticket[4],
            'subject': ticket[5],
            'description': ticket[6],
            'created_date': ticket[7],
            'last_update': ticket[8],
            'resolved_date': ticket[9],
            'assigned_agent': ticket[10],
            'escalation_level': ticket[11],
            'response_count': ticket[12],
            'messages': [
                {
                    'sender_type': msg[0],
                    'sender_name': msg[1],
                    'message': msg[2],
                    'timestamp': msg[3]
                } for msg in messages
            ],
            'timeline': [
                {
                    'event': event[0],
                    'description': event[1],
                    'timestamp': event[2]
                } for event in timeline
            ]
        }
    
    def get_user_tickets(self, user_id: int, status_filter: Optional[str] = None) -> List[Dict]:
        """Get all tickets for a user"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        if status_filter:
            cursor.execute('''
                SELECT id, category, priority, status, subject, created_date, last_update
                FROM support_tickets 
                WHERE user_id = ? AND status = ?
                ORDER BY created_date DESC
            ''', (user_id, status_filter))
        else:
            cursor.execute('''
                SELECT id, category, priority, status, subject, created_date, last_update
                FROM support_tickets 
                WHERE user_id = ?
                ORDER BY created_date DESC
            ''', (user_id,))
        
        tickets = []
        for row in cursor.fetchall():
            tickets.append({
                'id': row[0],
                'category': row[1],
                'priority': row[2],
                'status': row[3],
                'subject': row[4],
                'created_date': row[5],
                'last_update': row[6]
            })
        
        conn.close()
        return tickets
    
    def format_ticket_summary(self, ticket_id: int) -> str:
        """Format ticket information for display"""
        ticket = self.get_ticket_details(ticket_id)
        
        if not ticket:
            return "❌ Ticket not found"
        
        priority_emoji = {
            'low': '🟢',
            'medium': '🟡',
            'high': '🟠',
            'urgent': '🔴'
        }
        
        status_emoji = {
            'open': '📭',
            'in_progress': '⏳',
            'waiting_user_response': '⏸️',
            'waiting_internal': '🔄',
            'resolved': '✅',
            'closed': '🔒'
        }
        
        message = f"🎫 Ticket #{ticket['id']}\n\n"
        message += f"{status_emoji.get(ticket['status'], '📝')} **Status:** {ticket['status'].upper().replace('_', ' ')}\n"
        message += f"{priority_emoji.get(ticket['priority'], '⚪')} **Priority:** {ticket['priority'].upper()}\n"
        message += f"📁 **Category:** {ticket['category']}\n"
        message += f"📌 **Subject:** {ticket['subject']}\n\n"
        
        if ticket['assigned_agent']:
            message += f"👤 **Assigned to:** {ticket['assigned_agent']}\n"
        
        created = datetime.fromisoformat(ticket['created_date'])
        message += f"🕐 **Created:** {created.strftime('%Y-%m-%d %H:%M')}\n"
        
        if ticket['response_count'] > 0:
            message += f"💬 **Responses:** {ticket['response_count']}\n"
        
        if ticket['escalation_level'] > 0:
            message += f"⚠️ **Escalation Level:** {ticket['escalation_level']}\n"
        
        message += f"\n📝 **Description:**\n{ticket['description'][:200]}"
        
        if ticket['messages']:
            message += f"\n\n💬 **Latest Update:**\n"
            last_msg = ticket['messages'][-1]
            msg_time = datetime.fromisoformat(last_msg['timestamp'])
            message += f"{last_msg['sender_name']} ({msg_time.strftime('%Y-%m-%d %H:%M')}):\n"
            message += f"{last_msg['message'][:150]}"
        
        return message
    
    def get_support_analytics(self) -> Dict:
        """Get support system analytics"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT COUNT(*), AVG(response_count), 
                   AVG(JULIANDAY(resolved_date) - JULIANDAY(created_date)) * 24
            FROM support_tickets 
            WHERE resolved_date IS NOT NULL
        ''')
        row = cursor.fetchone()
        
        cursor.execute('''
            SELECT status, COUNT(*)
            FROM support_tickets 
            GROUP BY status
        ''')
        status_breakdown = dict(cursor.fetchall())
        
        cursor.execute('''
            SELECT category, COUNT(*)
            FROM support_tickets 
            GROUP BY category
        ''')
        category_breakdown = dict(cursor.fetchall())
        
        conn.close()
        
        return {
            'total_tickets': row[0] or 0,
            'avg_responses': round(row[1] or 0, 1),
            'avg_resolution_hours': round(row[2] or 0, 1),
            'status_breakdown': status_breakdown,
            'category_breakdown': category_breakdown
        }
