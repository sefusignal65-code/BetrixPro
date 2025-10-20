// API Base URL
const API_BASE = '';

// Fetch and display platform stats
async function loadStats() {
    try {
        const response = await fetch(`${API_BASE}/api/stats`);
        const data = await response.json();
        
        if (data.success) {
            document.getElementById('total-users').textContent = data.data.total_users;
            document.getElementById('total-bets').textContent = data.data.total_bets;
            document.getElementById('total-referrals').textContent = data.data.total_referrals;
        }
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

// Fetch and display live matches
async function loadLiveMatches() {
    try {
        const response = await fetch(`${API_BASE}/api/live-matches`);
        const data = await response.json();
        
        const container = document.getElementById('live-matches');
        
        if (data.success && data.data.length > 0) {
            container.innerHTML = data.data.map(match => `
                <div class="match-card">
                    <div class="match-league">${match.league}</div>
                    <div class="match-teams">${match.home_team} vs ${match.away_team}</div>
                    <div class="match-score">${match.home_score} - ${match.away_score}</div>
                    <div class="match-status">⚡ ${match.status}</div>
                    <div class="match-odds">
                        <div class="odd-btn">Home: ${match.odds.home}</div>
                        <div class="odd-btn">Draw: ${match.odds.draw}</div>
                        <div class="odd-btn">Away: ${match.odds.away}</div>
                    </div>
                </div>
            `).join('');
        } else {
            container.innerHTML = '<div class="loading">No live matches at the moment</div>';
        }
    } catch (error) {
        console.error('Error loading live matches:', error);
        document.getElementById('live-matches').innerHTML = 
            '<div class="loading">Error loading matches. Please try again.</div>';
    }
}

// Fetch and display upcoming matches
async function loadUpcomingMatches() {
    try {
        const response = await fetch(`${API_BASE}/api/upcoming-matches`);
        const data = await response.json();
        
        const container = document.getElementById('upcoming-matches');
        
        if (data.success && data.data.length > 0) {
            container.innerHTML = data.data.map(match => `
                <div class="match-card">
                    <div class="match-league">${match.league}</div>
                    <div class="match-teams">${match.home_team} vs ${match.away_team}</div>
                    <div class="match-time">🕐 ${match.kickoff}</div>
                    <div class="match-odds">
                        <div class="odd-btn">Home: ${match.odds.home}</div>
                        <div class="odd-btn">Draw: ${match.odds.draw}</div>
                        <div class="odd-btn">Away: ${match.odds.away}</div>
                    </div>
                </div>
            `).join('');
        } else {
            container.innerHTML = '<div class="loading">No upcoming matches found</div>';
        }
    } catch (error) {
        console.error('Error loading upcoming matches:', error);
        document.getElementById('upcoming-matches').innerHTML = 
            '<div class="loading">Error loading matches. Please try again.</div>';
    }
}

// Fetch and display betting tips
async function loadBettingTips() {
    try {
        const response = await fetch(`${API_BASE}/api/betting-tips`);
        const data = await response.json();
        
        const container = document.getElementById('betting-tips');
        
        if (data.success && data.data.length > 0) {
            container.innerHTML = data.data.map(tip => `
                <div class="tip-card">
                    <div class="tip-match">⚽ ${tip.match}</div>
                    <div class="tip-recommendation">💡 ${tip.tip} @ ${tip.odds}</div>
                    <div class="tip-confidence">📈 Confidence: ${tip.confidence}</div>
                    <div class="tip-reasoning">${tip.reasoning}</div>
                </div>
            `).join('');
        } else {
            container.innerHTML = '<div class="loading">No tips available</div>';
        }
    } catch (error) {
        console.error('Error loading betting tips:', error);
        document.getElementById('betting-tips').innerHTML = 
            '<div class="loading">Error loading tips. Please try again.</div>';
    }
}

// Fetch and display affiliate sites
async function loadAffiliateSites() {
    try {
        const response = await fetch(`${API_BASE}/api/affiliate-links`);
        const data = await response.json();
        
        const container = document.getElementById('affiliate-sites');
        
        if (data.success && data.data) {
            const sites = Object.values(data.data);
            container.innerHTML = sites.map(site => `
                <div class="site-card">
                    <div class="site-name">${site.name}</div>
                    <div class="site-commission">💰 ${Math.round(site.commission * 100)}% Commission</div>
                    <a href="${site.affiliate_link}" target="_blank" class="site-link">
                        Visit ${site.name}
                    </a>
                </div>
            `).join('');
        } else {
            container.innerHTML = '<div class="loading">No betting sites available</div>';
        }
    } catch (error) {
        console.error('Error loading affiliate sites:', error);
        document.getElementById('affiliate-sites').innerHTML = 
            '<div class="loading">Error loading sites. Please try again.</div>';
    }
}

// Auto-refresh live data every 30 seconds
function startAutoRefresh() {
    setInterval(() => {
        loadLiveMatches();
    }, 30000);
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    loadStats();
    loadLiveMatches();
    loadUpcomingMatches();
    loadBettingTips();
    loadAffiliateSites();
    startAutoRefresh();
});
