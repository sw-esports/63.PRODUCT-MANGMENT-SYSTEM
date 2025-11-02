// Enhanced Admin UI System
(function() {
    'use strict';
    
    const THEME_KEY = 'pms_theme';
    const ANIMATION_DURATION = 300;
    
    // Theme Management
    function applyTheme(theme) {
        const root = document.documentElement;
        if (theme === 'light') {
            root.classList.add('light');
        } else {
            root.classList.remove('light');
        }
        
        // Update charts if they exist
        if (window.pmsCharts) {
            Object.values(window.pmsCharts).forEach(chart => {
                updateChartTheme(chart);
            });
        }
    }
    
    function toggleTheme() {
        const current = localStorage.getItem(THEME_KEY) || 'dark';
        const next = current === 'dark' ? 'light' : 'dark';
        localStorage.setItem(THEME_KEY, next);
        
        // Add rotation animation
        const toggle = document.querySelector('.theme-toggle');
        if (toggle) {
            toggle.classList.add('rotating');
            setTimeout(() => toggle.classList.remove('rotating'), 600);
        }
        
        applyTheme(next);
        
        // Show theme change notification
        const icon = next === 'light' ? '☀️' : '🌙';
        pmsToast(`${icon} Switched to ${next} theme`, 'success');
    }
    
    // Sidebar Toggle Functionality
    function toggleSidebar() {
        const sidebar = document.querySelector('.sidebar');
        const mainContent = document.querySelector('.main-content');
        
        if (sidebar && mainContent) {
            sidebar.classList.toggle('collapsed');
            mainContent.classList.toggle('sidebar-collapsed');
            
            // Save sidebar state
            const isCollapsed = sidebar.classList.contains('collapsed');
            localStorage.setItem('pms_sidebar_collapsed', isCollapsed);
        }
    }
    
    // Mobile Sidebar Toggle
    function toggleMobileSidebar() {
        const sidebar = document.querySelector('.sidebar');
        if (sidebar) {
            sidebar.classList.toggle('show');
        }
    }
    
    // Initialize sidebar state
    function initSidebar() {
        const sidebar = document.querySelector('.sidebar');
        const mainContent = document.querySelector('.main-content');
        const isCollapsed = localStorage.getItem('pms_sidebar_collapsed') === 'true';
        
        if (isCollapsed && sidebar && mainContent) {
            sidebar.classList.add('collapsed');
            mainContent.classList.add('sidebar-collapsed');
        }
    }
    
    // Initialize theme
    const savedTheme = localStorage.getItem(THEME_KEY) || 'dark';
    applyTheme(savedTheme);
    
    // Chart Theme Support
    function getChartTheme() {
        const isLight = document.documentElement.classList.contains('light');
        return {
            backgroundColor: isLight ? '#ffffff' : '#1e293b',
            gridColor: isLight ? '#e5e7eb' : '#475569',
            textColor: isLight ? '#6b7280' : '#e2e8f0',
            primaryColor: isLight ? 'rgba(79, 70, 229, 0.8)' : 'rgba(99, 102, 241, 0.8)',
            secondaryColor: isLight ? 'rgba(220, 38, 38, 0.8)' : 'rgba(239, 68, 68, 0.8)',
            accentColor: isLight ? 'rgba(5, 150, 105, 0.8)' : 'rgba(16, 185, 129, 0.8)',
            warningColor: isLight ? 'rgba(217, 119, 6, 0.8)' : 'rgba(245, 158, 11, 0.8)'
        };
    }
    
    function updateChartTheme(chart) {
        const theme = getChartTheme();
        
        // Update chart options
        chart.options.scales.x.grid.color = theme.gridColor;
        chart.options.scales.y.grid.color = theme.gridColor;
        chart.options.scales.x.ticks.color = theme.textColor;
        chart.options.scales.y.ticks.color = theme.textColor;
        
        if (chart.options.scales.y1) {
            chart.options.scales.y1.grid.color = theme.gridColor;
            chart.options.scales.y1.ticks.color = theme.textColor;
        }
        
        chart.options.plugins.legend.labels.color = theme.textColor;
        
        // Update dataset colors
        chart.data.datasets.forEach((dataset, index) => {
            switch (index) {
                case 0:
                    dataset.backgroundColor = theme.primaryColor;
                    dataset.borderColor = theme.primaryColor.replace('0.8', '1');
                    break;
                case 1:
                    dataset.backgroundColor = theme.secondaryColor;
                    dataset.borderColor = theme.secondaryColor.replace('0.8', '1');
                    break;
                case 2:
                    dataset.backgroundColor = theme.accentColor;
                    dataset.borderColor = theme.accentColor.replace('0.8', '1');
                    break;
                default:
                    dataset.backgroundColor = theme.warningColor;
                    dataset.borderColor = theme.warningColor.replace('0.8', '1');
            }
        });
        
        chart.update('none');
    }
    
    // Product Card Selection
    function selectCard(element) {
        // Remove selection from all cards
        document.querySelectorAll('.product-card').forEach(card => {
            card.classList.remove('selected');
        });
        
        // Add selection to clicked card
        const card = element.closest('.product-card');
        if (card) {
            card.classList.add('selected');
            
            // Update form if present
            const productId = card.dataset.id;
            const select = document.getElementById('product_id');
            if (select && productId) {
                select.value = productId;
                select.dispatchEvent(new Event('change'));
            }
            
            // Smooth scroll to form if on mobile
            if (window.innerWidth <= 768) {
                const form = document.getElementById('saleForm');
                if (form) {
                    form.scrollIntoView({ behavior: 'smooth', block: 'center' });
                }
            }
        }
    }
    
    // Enhanced Toast Notifications
    function showToast(message, type = 'info', duration = 4000) {
        const toast = document.createElement('div');
        toast.className = `toast align-items-center text-white border-0 fade show`;
        
        const bgClass = {
            'success': 'bg-success',
            'error': 'bg-danger',
            'warning': 'bg-warning',
            'info': 'bg-info'
        }[type] || 'bg-info';
        
        toast.classList.add(bgClass);
        
        const icon = {
            'success': 'fas fa-check-circle',
            'error': 'fas fa-exclamation-triangle',
            'warning': 'fas fa-exclamation-circle',
            'info': 'fas fa-info-circle'
        }[type] || 'fas fa-info-circle';
        
        toast.innerHTML = `
            <div class="d-flex">
                <div class="toast-body d-flex align-items-center">
                    <i class="${icon} me-2"></i>
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" onclick="this.parentElement.parentElement.remove()"></button>
            </div>
        `;
        
        // Create container if it doesn't exist
        let container = document.querySelector('.toast-container');
        if (!container) {
            container = document.createElement('div');
            container.className = 'toast-container position-fixed bottom-0 end-0 p-3';
            document.body.appendChild(container);
        }
        
        container.appendChild(toast);
        
        // Auto-remove after duration
        setTimeout(() => {
            if (toast.parentElement) {
                toast.classList.add('hiding');
                setTimeout(() => toast.remove(), 300);
            }
        }, duration);
    }
    
    // Quick Sale Handler
    function quickSale(button) {
        const row = button.closest('tr');
        const productId = button.dataset.id;
        const productName = button.dataset.name;
        const stock = parseInt(button.dataset.stock);
        
        if (stock <= 0) {
            showToast(`${productName} is out of stock!`, 'error');
            return;
        }
        
        // Create quick sale modal or redirect
        const quantity = prompt(`How many ${productName} would you like to sell?`, '1');
        if (quantity && parseInt(quantity) > 0) {
            if (parseInt(quantity) > stock) {
                showToast(`Insufficient stock! Available: ${stock}`, 'error');
                return;
            }
            
            // Redirect to record sale with pre-filled data
            const params = new URLSearchParams({
                product_id: productId,
                quantity: quantity
            });
            window.location.href = `/admin/record_sale?${params.toString()}`;
        }
    }
    
    // Delete Product Handler
    function deleteProduct(button) {
        const productId = button.dataset.id;
        const productName = button.dataset.name;
        
        if (confirm(`Are you sure you want to delete "${productName}"? This action cannot be undone.`)) {
            // Show loading state
            button.innerHTML = '<i class="fas fa-spinner fa-spin"></i>';
            button.disabled = true;
            
            // Submit delete form or make AJAX request
            window.location.href = `/admin/product/delete/${productId}`;
        }
    }
    
    // Initialize charts storage
    window.pmsCharts = window.pmsCharts || {};
    
    // Chart creation helper
    function createChart(ctx, config, chartId) {
        const theme = getChartTheme();
        
        // Apply theme to config
        if (config.options && config.options.scales) {
            Object.keys(config.options.scales).forEach(scaleKey => {
                const scale = config.options.scales[scaleKey];
                if (scale.grid) scale.grid.color = theme.gridColor;
                if (scale.ticks) scale.ticks.color = theme.textColor;
            });
        }
        
        if (config.options && config.options.plugins && config.options.plugins.legend) {
            config.options.plugins.legend.labels.color = theme.textColor;
        }
        
        // Apply theme colors to datasets
        if (config.data && config.data.datasets) {
            config.data.datasets.forEach((dataset, index) => {
                switch (index) {
                    case 0:
                        dataset.backgroundColor = theme.primaryColor;
                        dataset.borderColor = theme.primaryColor.replace('0.8', '1');
                        break;
                    case 1:
                        dataset.backgroundColor = theme.secondaryColor;
                        dataset.borderColor = theme.secondaryColor.replace('0.8', '1');
                        break;
                    case 2:
                        dataset.backgroundColor = theme.accentColor;
                        dataset.borderColor = theme.accentColor.replace('0.8', '1');
                        break;
                    default:
                        dataset.backgroundColor = theme.warningColor;
                        dataset.borderColor = theme.warningColor.replace('0.8', '1');
                }
            });
        }
        
        const chart = new Chart(ctx, config);
        if (chartId) {
            window.pmsCharts[chartId] = chart;
        }
        
        return chart;
    }
    
    // Initialize fade-in animations
    function initAnimations() {
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('fade-in');
                    observer.unobserve(entry.target);
                }
            });
        }, observerOptions);
        
        document.querySelectorAll('.card, .stat-card, .table-container').forEach(el => {
            observer.observe(el);
        });
    }
    
    // Update admin time display
    function updateAdminTime() {
        const timeElement = document.getElementById('adminTime');
        if (timeElement) {
            const now = new Date();
            const timeString = now.toLocaleString('en-US', {
                weekday: 'short',
                year: 'numeric',
                month: 'short',
                day: 'numeric',
                hour: '2-digit',
                minute: '2-digit',
                second: '2-digit'
            });
            timeElement.textContent = timeString;
        }
    }
    
    // Initialize when DOM is loaded
    document.addEventListener('DOMContentLoaded', function() {
        initAnimations();
        initSidebar();
        updateAdminTime();
        setInterval(updateAdminTime, 1000);
        
        // Add click outside listener for mobile sidebar
        document.addEventListener('click', function(e) {
            const sidebar = document.querySelector('.sidebar');
            const mobileToggle = document.querySelector('.mobile-menu-toggle');
            
            if (window.innerWidth <= 768 && sidebar && sidebar.classList.contains('show')) {
                if (!sidebar.contains(e.target) && !mobileToggle?.contains(e.target)) {
                    sidebar.classList.remove('show');
                }
            }
        });
    });
    
    // Expose functions to global scope
    window.pmsToggleTheme = toggleTheme;
    window.pmsToggleSidebar = toggleSidebar;
    window.pmsToggleMobileSidebar = toggleMobileSidebar;
    window.pmsSelectCard = selectCard;
    window.pmsToast = showToast;
    window.pmsQuickSale = quickSale;
    window.pmsDeleteProduct = deleteProduct;
    window.pmsCreateChart = createChart;
    window.pmsGetChartTheme = getChartTheme;
    
})();