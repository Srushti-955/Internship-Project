/* 3 Different Background Animations */
(function () {
    const canvas = document.getElementById("bg-canvas");
    if (!canvas) return;

    const ctx = canvas.getContext("2d");
    let width, height;
    let particles = [];
    let animationId;
    let currentMode = localStorage.getItem('bg-mode') || 'nodes';

    const CONFIG = {
        nodes: {
            count: 80,
            linkDist: 150,
            speed: 0.5,
            colors: ['#2c74ff', '#6658ff', '#53e3a6']
        },
        bubbles: {
            count: 40,
            maxRadius: 100,
            speed: 0.8,
            colors: ['rgba(79, 70, 229, 0.15)', 'rgba(124, 58, 237, 0.15)', 'rgba(16, 185, 129, 0.15)']
        },
        stars: {
            count: 200,
            speed: 0.2,
            colors: ['#ffffff', '#ffd577', '#59b3ff']
        }
    };

    function resize() {
        width = canvas.width = window.innerWidth;
        height = canvas.height = window.innerHeight;
        initParticles();
    }

    function initParticles() {
        particles = [];
        const mode = CONFIG[currentMode];
        for (let i = 0; i < mode.count; i++) {
            if (currentMode === 'nodes') {
                particles.push({
                    x: Math.random() * width,
                    y: Math.random() * height,
                    vx: (Math.random() - 0.5) * mode.speed,
                    vy: (Math.random() - 0.5) * mode.speed,
                    radius: Math.random() * 2 + 1,
                    color: mode.colors[Math.floor(Math.random() * mode.colors.length)]
                });
            } else if (currentMode === 'bubbles') {
                particles.push({
                    x: Math.random() * width,
                    y: Math.random() * height,
                    vx: (Math.random() - 0.5) * mode.speed,
                    vy: (Math.random() - 0.5) * mode.speed,
                    radius: Math.random() * mode.maxRadius + 5,
                    color: mode.colors[Math.floor(Math.random() * mode.colors.length)]
                });
            } else if (currentMode === 'stars') {
                particles.push({
                    x: Math.random() * width,
                    y: Math.random() * height,
                    speed: Math.random() * mode.speed + 0.1,
                    radius: Math.random() * 1.5,
                    opacity: Math.random(),
                    color: mode.colors[Math.floor(Math.random() * mode.colors.length)]
                });
            }
        }
    }

    function draw() {
        ctx.clearRect(0, 0, width, height);
        
        // Draw background gradient based on theme
        const isDark = document.body.classList.contains('dark');
        const gradient = ctx.createLinearGradient(0, 0, width, height);
        if (isDark) {
            gradient.addColorStop(0, '#0f172a');
            gradient.addColorStop(1, '#1e1b4b');
        } else {
            gradient.addColorStop(0, '#f8faff');
            gradient.addColorStop(1, '#e0e7ff');
        }
        ctx.fillStyle = gradient;
        ctx.fillRect(0, 0, width, height);

        if (currentMode === 'nodes') {
            drawNodes();
        } else if (currentMode === 'bubbles') {
            drawBubbles();
        } else if (currentMode === 'stars') {
            drawStars();
        }

        animationId = requestAnimationFrame(draw);
    }

    function drawNodes() {
        const mode = CONFIG.nodes;
        for (let i = 0; i < particles.length; i++) {
            const p = particles[i];
            p.x += p.vx;
            p.y += p.vy;

            if (p.x < 0 || p.x > width) p.vx *= -1;
            if (p.y < 0 || p.y > height) p.vy *= -1;

            ctx.beginPath();
            ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
            ctx.fillStyle = p.color;
            ctx.fill();

            for (let j = i + 1; j < particles.length; j++) {
                const p2 = particles[j];
                const dx = p.x - p2.x;
                const dy = p.y - p2.y;
                const dist = Math.sqrt(dx * dx + dy * dy);

                if (dist < mode.linkDist) {
                    ctx.beginPath();
                    ctx.strokeStyle = p.color;
                    ctx.globalAlpha = 1 - (dist / mode.linkDist);
                    ctx.lineWidth = 0.5;
                    ctx.moveTo(p.x, p.y);
                    ctx.lineTo(p2.x, p2.y);
                    ctx.stroke();
                    ctx.globalAlpha = 1;
                }
            }
        }
    }

    function drawBubbles() {
        for (const p of particles) {
            p.x += p.vx;
            p.y += p.vy;

            if (p.x < -p.radius) p.x = width + p.radius;
            if (p.x > width + p.radius) p.x = -p.radius;
            if (p.y < -p.radius) p.y = height + p.radius;
            if (p.y > height + p.radius) p.y = -p.radius;

            ctx.beginPath();
            ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
            ctx.fillStyle = p.color;
            ctx.fill();
        }
    }

    function drawStars() {
        for (const p of particles) {
            p.y -= p.speed;
            if (p.y < 0) {
                p.y = height;
                p.x = Math.random() * width;
            }

            p.opacity += (Math.random() - 0.5) * 0.1;
            if (p.opacity < 0) p.opacity = 0;
            if (p.opacity > 1) p.opacity = 1;

            ctx.beginPath();
            ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
            ctx.fillStyle = p.color;
            ctx.globalAlpha = p.opacity;
            ctx.fill();
            ctx.globalAlpha = 1;
        }
    }

    window.addEventListener('resize', resize);
    
    // Listen for custom event to change animation
    window.addEventListener('change-bg', (e) => {
        currentMode = e.detail.mode;
        localStorage.setItem('bg-mode', currentMode);
        initParticles();
    });

    // Global Theme Toggle
    window.toggleMode = function() {
        document.body.classList.toggle("dark");
        const mode = document.body.classList.contains("dark") ? "dark" : "light";
        localStorage.setItem("ui-mode", mode);
        updateThemeUI(mode);
    };

    window.updateThemeUI = function(mode) {
        const btn = document.getElementById('theme-toggle');
        if (!btn) return;
        if (mode === "dark") {
            btn.innerHTML = '<i class="fa-solid fa-sun"></i> Light Mode';
        } else {
            btn.innerHTML = '<i class="fa-solid fa-moon"></i> Dark Mode';
        }
    };

    // Apply saved theme and bg mode on load
    (function init() {
        const savedTheme = localStorage.getItem('ui-mode') || 'light';
        if (savedTheme === 'dark') {
            document.body.classList.add('dark');
        }
        updateThemeUI(savedTheme);
        
        resize();
        draw();
    })();
})();