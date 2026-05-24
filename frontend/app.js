/**
 * The Chronicle - Frontend Application
 * Handles UI interactions, API calls, and real-time updates
 */

const API_BASE = 'http://localhost:8000/api';

// State management
const state = {
    currentSection: 'home',
    worldState: null,
    factions: [],
    articles: [],
    events: [],
    selectedArticle: null,
};

// ============================================================================
// INITIALIZATION
// ============================================================================

document.addEventListener('DOMContentLoaded', () => {
    initializeEventListeners();
    loadInitialData();
    setInterval(refreshData, 10000); // Refresh every 10 seconds
});

function initializeEventListeners() {
    // Navigation
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const section = link.dataset.section;
            navigateToSection(section);
        });
    });
    
    // Modal
    const modal = document.getElementById('article-modal');
    const closeBtn = document.getElementById('modal-close');
    
    closeBtn.addEventListener('click', () => {
        modal.classList.remove('active');
    });
    
    modal.addEventListener('click', (e) => {
        if (e.target === modal) {
            modal.classList.remove('active');
        }
    });
}

// ============================================================================
// DATA LOADING
// ============================================================================

async function loadInitialData() {
    try {
        await Promise.all([
            loadWorldState(),
            loadFactions(),
            loadArticles(),
            loadEvents(),
        ]);
        
        renderHomepage();
    } catch (error) {
        console.error('Error loading initial data:', error);
    }
}

async function refreshData() {
    try {
        await loadWorldState();
        await loadArticles();
        await loadEvents();
        
        if (state.currentSection === 'home') {
            renderHomepage();
        }
    } catch (error) {
        console.error('Error refreshing data:', error);
    }
}

async function loadWorldState() {
    try {
        const response = await fetch(`${API_BASE}/world/state`);
        if (!response.ok) throw new Error('Failed to load world state');
        state.worldState = await response.json();
        updateWorldDisplay();
    } catch (error) {
        console.error('Error loading world state:', error);
    }
}

async function loadFactions() {
    try {
        const response = await fetch(`${API_BASE}/factions`);
        if (!response.ok) throw new Error('Failed to load factions');
        state.factions = await response.json();
    } catch (error) {
        console.error('Error loading factions:', error);
    }
}

async function loadArticles(category = null, limit = 50) {
    try {
        let url = `${API_BASE}/articles?limit=${limit}`;
        if (category) {
            url = `${API_BASE}/articles/category/${category}?limit=${limit}`;
        }
        
        const response = await fetch(url);
        if (!response.ok) throw new Error('Failed to load articles');
        const data = await response.json();
        state.articles = data.articles || data;
    } catch (error) {
        console.error('Error loading articles:', error);
    }
}

async function loadEvents() {
    try {
        const response = await fetch(`${API_BASE}/events?limit=50`);
        if (!response.ok) throw new Error('Failed to load events');
        const data = await response.json();
        state.events = data.events || [];
    } catch (error) {
        console.error('Error loading events:', error);
    }
}

// ============================================================================
// NAVIGATION & SECTIONS
// ============================================================================

function navigateToSection(section) {
    state.currentSection = section;
    
    // Update nav links
    document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.remove('active');
        if (link.dataset.section === section) {
            link.classList.add('active');
        }
    });
    
    // Render section
    switch (section) {
        case 'home':
            renderHomepage();
            break;
        case 'politics':
            renderCategory('politics');
            break;
        case 'war':
            renderCategory('war');
            break;
        case 'economy':
            renderCategory('economy');
            break;
        case 'disaster':
            renderCategory('disaster');
            break;
        case 'factions':
            renderFactionsPage();
            break;
        case 'archive':
            renderArchive();
            break;
        default:
            renderHomepage();
    }
}

// ============================================================================
// RENDERING FUNCTIONS
// ============================================================================

function updateWorldDisplay() {
    if (!state.worldState) return;
    
    const dateEl = document.getElementById('world-date');
    const tickEl = document.getElementById('tick-counter');
    
    if (dateEl) {
        dateEl.textContent = `Year ${state.worldState.year}, ${state.worldState.season}`;
    }
    
    if (tickEl) {
        tickEl.textContent = `Tick: ${state.worldState.tick}`;
    }
}

function renderHomepage() {
    // Featured article
    const featured = state.articles.find(a => a.is_featured) || state.articles[0];
    if (featured) {
        renderFeaturedArticle(featured);
    }
    
    // Breaking news (most recent)
    const breaking = state.articles.slice(0, 5);
    renderArticleList('breaking-news', breaking);
    
    // Politics articles
    const politics = state.articles.filter(a => a.category === 'politics').slice(0, 5);
    renderArticleList('politics-articles', politics);
    
    // Economy articles
    const economy = state.articles.filter(a => a.category === 'economy').slice(0, 5);
    renderArticleList('economy-articles', economy);
    
    // Factions
    renderFactionsGrid();
    
    // Events timeline
    renderEventsTimeline();
}

function renderFeaturedArticle(article) {
    const section = document.getElementById('featured-section');
    if (!section) return;
    
    const headline = document.getElementById('featured-headline');
    const byline = document.getElementById('featured-byline');
    const excerpt = document.getElementById('featured-excerpt');
    const link = document.getElementById('featured-link');
    
    if (headline) headline.textContent = article.title;
    if (byline) byline.textContent = `By ${article.author}`;
    if (excerpt) excerpt.textContent = article.content.substring(0, 200) + '...';
    if (link) {
        link.href = '#';
        link.addEventListener('click', (e) => {
            e.preventDefault();
            showArticleModal(article);
        });
    }
}

function renderArticleList(elementId, articles) {
    const container = document.getElementById(elementId);
    if (!container) return;
    
    if (articles.length === 0) {
        container.innerHTML = '<div class="article-item loading">No articles available</div>';
        return;
    }
    
    container.innerHTML = articles.map(article => `
        <div class="article-item" onclick="showArticleModal(${JSON.stringify(article).replace(/"/g, '&quot;')})">
            <div class="article-headline">${article.title}</div>
            <div class="article-meta">
                By ${article.author} • ${formatDate(article.published_at)}
            </div>
            <div class="article-excerpt">${article.content.substring(0, 150)}...</div>
        </div>
    `).join('');
}

function renderFactionsGrid() {
    const container = document.getElementById('factions-grid');
    if (!container) return;
    
    if (state.factions.length === 0) {
        container.innerHTML = '<div class="faction-card loading">No factions available</div>';
        return;
    }
    
    container.innerHTML = state.factions.map(faction => `
        <div class="faction-card">
            <div class="faction-name" style="color: ${faction.color}">${faction.name}</div>
            <div class="faction-info">${faction.government_type}</div>
            <div class="faction-info">Population: ${formatNumber(faction.population)}</div>
            
            <div class="faction-stat">
                <span class="faction-stat-label">Stability:</span>
                <span class="faction-stat-value">${(faction.stability * 100).toFixed(0)}%</span>
            </div>
            <div class="stat-bar">
                <div class="stat-bar-fill" style="width: ${faction.stability * 100}%"></div>
            </div>
            
            <div class="faction-stat">
                <span class="faction-stat-label">Military:</span>
                <span class="faction-stat-value">${(faction.military_strength * 100).toFixed(0)}%</span>
            </div>
            <div class="stat-bar">
                <div class="stat-bar-fill" style="width: ${faction.military_strength * 100}%"></div>
            </div>
            
            <div class="faction-stat">
                <span class="faction-stat-label">Economy:</span>
                <span class="faction-stat-value">${(faction.economic_power * 100).toFixed(0)}%</span>
            </div>
            <div class="stat-bar">
                <div class="stat-bar-fill" style="width: ${faction.economic_power * 100}%"></div>
            </div>
        </div>
    `).join('');
}

function renderEventsTimeline() {
    const container = document.getElementById('events-timeline');
    if (!container) return;
    
    if (state.events.length === 0) {
        container.innerHTML = '<div class="timeline-item loading">No events available</div>';
        return;
    }
    
    container.innerHTML = state.events.slice(0, 10).map(event => `
        <div class="timeline-item">
            <div class="timeline-tick">Tick ${event.tick}</div>
            <div class="timeline-event">
                ${event.description}
                <span class="timeline-severity">${event.type.replace('_', ' ').toUpperCase()}</span>
            </div>
        </div>
    `).join('');
}

function renderCategory(category) {
    const articles = state.articles.filter(a => a.category === category);
    
    const mainContent = document.querySelector('.main-content');
    mainContent.innerHTML = `
        <h2 style="color: var(--color-accent); margin-bottom: 2rem; text-transform: uppercase; letter-spacing: 0.1em;">
            ${category.toUpperCase()}
        </h2>
        <div id="category-articles"></div>
    `;
    
    renderArticleList('category-articles', articles);
}

function renderFactionsPage() {
    const mainContent = document.querySelector('.main-content');
    mainContent.innerHTML = `
        <h2 style="color: var(--color-accent); margin-bottom: 2rem; text-transform: uppercase; letter-spacing: 0.1em;">
            FACTIONS OF THE REALM
        </h2>
        <div id="factions-detail"></div>
    `;
    
    const container = document.getElementById('factions-detail');
    
    if (state.factions.length === 0) {
        container.innerHTML = '<p>No factions available</p>';
        return;
    }
    
    container.innerHTML = state.factions.map(faction => `
        <div style="margin-bottom: 2rem; padding: 1.5rem; background-color: rgba(42, 32, 21, 0.5); border: 1px solid var(--color-border); border-left: 4px solid ${faction.color};">
            <h3 style="color: ${faction.color}; margin-bottom: 1rem;">${faction.name}</h3>
            <p style="margin-bottom: 1rem;">${faction.description}</p>
            
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem;">
                <div>
                    <strong>Government:</strong> ${faction.government_type}
                </div>
                <div>
                    <strong>Religion:</strong> ${faction.religion}
                </div>
                <div>
                    <strong>Population:</strong> ${formatNumber(faction.population)}
                </div>
                <div>
                    <strong>Treasury:</strong> ${formatNumber(faction.treasury)}
                </div>
                <div>
                    <strong>Stability:</strong> ${(faction.stability * 100).toFixed(0)}%
                </div>
                <div>
                    <strong>Military Strength:</strong> ${(faction.military_strength * 100).toFixed(0)}%
                </div>
                <div>
                    <strong>Economic Power:</strong> ${(faction.economic_power * 100).toFixed(0)}%
                </div>
            </div>
        </div>
    `).join('');
}

function renderArchive() {
    const mainContent = document.querySelector('.main-content');
    mainContent.innerHTML = `
        <h2 style="color: var(--color-accent); margin-bottom: 2rem; text-transform: uppercase; letter-spacing: 0.1em;">
            ARCHIVE
        </h2>
        <div id="archive-articles"></div>
    `;
    
    renderArticleList('archive-articles', state.articles.slice(0, 50));
}

// ============================================================================
// MODAL FUNCTIONS
// ============================================================================

function showArticleModal(article) {
    const modal = document.getElementById('article-modal');
    const title = document.getElementById('modal-title');
    const author = document.getElementById('modal-author');
    const date = document.getElementById('modal-date');
    const content = document.getElementById('modal-content');
    
    if (title) title.textContent = article.title;
    if (author) author.textContent = `By ${article.author}`;
    if (date) date.textContent = formatDate(article.published_at);
    if (content) content.textContent = article.content;
    
    modal.classList.add('active');
}

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
    });
}

function formatNumber(num) {
    if (num >= 1000000) {
        return (num / 1000000).toFixed(1) + 'M';
    } else if (num >= 1000) {
        return (num / 1000).toFixed(1) + 'K';
    }
    return num.toString();
}
