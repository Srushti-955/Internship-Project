/* Cluster-style animated background */
(function () {
    const canvas = document.getElementById("bg-canvas");
    if (!canvas) return;

    const ctx = canvas.getContext("2d");
    let width = 0;
    let height = 0;
    let particles = [];
    const pointer = { x: 0, y: 0 };

    const CONFIG = {
        count: 120,
        depth: 900,
        fov: 540,
        maxLinkDistance: 200,
        minRadius: 1.2,
        maxRadius: 3.8,
        drift: 0.16,
        orbitRadius: 80,
        orbitSpeed: 0.0005,
        colors: [
            [27, 223, 255],
            [117, 79, 255],
            [255, 90, 170]
        ]
    };

    function randomBetween(min, max) {
        return min + Math.random() * (max - min);
    }

    function resize() {
        width = canvas.width = window.innerWidth;
        height = canvas.height = window.innerHeight;
    }

    function project(point) {
        const scale = CONFIG.fov / (CONFIG.fov + point.z);
        return {
            x: point.x * scale + width / 2,
            y: point.y * scale + height / 2,
            scale
        };
    }

    function createParticles() {
        particles = [];
        for (let i = 0; i < CONFIG.count; i += 1) {
            particles.push({
                x: randomBetween(-width, width),
                y: randomBetween(-height, height),
                z: randomBetween(0, CONFIG.depth),
                vx: randomBetween(-CONFIG.drift, CONFIG.drift),
                vy: randomBetween(-CONFIG.drift, CONFIG.drift),
                vz: randomBetween(-CONFIG.drift * 0.2, CONFIG.drift * 0.2),
                radius: randomBetween(CONFIG.minRadius, CONFIG.maxRadius),
                color: CONFIG.colors[Math.floor(Math.random() * CONFIG.colors.length)],
                phase: randomBetween(0, Math.PI * 2),
                orbit: randomBetween(20, CONFIG.orbitRadius)
            });
        }
    }

    function drawBackground() {
        const gradient = ctx.createRadialGradient(
            width * 0.5, height * 0.45, 20,
            width * 0.5, height * 0.5, Math.max(width, height)
        );
        gradient.addColorStop(0, "#12254f");
        gradient.addColorStop(0.55, "#0a1530");
        gradient.addColorStop(1, "#040913");
        ctx.fillStyle = gradient;
        ctx.fillRect(0, 0, width, height);
    }

    function drawFrame(timestamp) {
        drawBackground();
        const time = timestamp * CONFIG.orbitSpeed;
        const influenceX = (pointer.x - width / 2) * 0.00009;
        const influenceY = (pointer.y - height / 2) * 0.00009;
        const sorted = [...particles].sort((a, b) => b.z - a.z);

        for (let i = 0; i < sorted.length; i += 1) {
            const p1 = sorted[i];
            const s1 = project(p1);

            for (let j = i + 1; j < sorted.length; j += 1) {
                const p2 = sorted[j];
                const dx = p1.x - p2.x;
                const dy = p1.y - p2.y;
                const dz = (p1.z - p2.z) * 0.6;
                const distance = Math.sqrt(dx * dx + dy * dy + dz * dz);
                if (distance > CONFIG.maxLinkDistance) continue;

                const s2 = project(p2);
                const alpha = (1 - distance / CONFIG.maxLinkDistance) * 0.42 * s1.scale;
                const blend = ctx.createLinearGradient(s1.x, s1.y, s2.x, s2.y);
                blend.addColorStop(0, `rgba(${p1.color.join(",")}, ${alpha})`);
                blend.addColorStop(1, `rgba(${p2.color.join(",")}, ${alpha})`);
                ctx.strokeStyle = blend;
                ctx.lineWidth = Math.max(0.4, s1.scale);
                ctx.beginPath();
                ctx.moveTo(s1.x, s1.y);
                ctx.lineTo(s2.x, s2.y);
                ctx.stroke();
            }
        }

        for (const particle of particles) {
            const orbitX = Math.cos(time + particle.phase) * particle.orbit * 0.012;
            const orbitY = Math.sin(time + particle.phase) * particle.orbit * 0.012;
            particle.x += particle.vx + influenceX * (particle.z / CONFIG.depth) + orbitX;
            particle.y += particle.vy + influenceY * (particle.z / CONFIG.depth) + orbitY;
            particle.z += particle.vz;

            if (particle.x > width) particle.x = -width;
            if (particle.x < -width) particle.x = width;
            if (particle.y > height) particle.y = -height;
            if (particle.y < -height) particle.y = height;
            if (particle.z > CONFIG.depth) particle.z = 0;
            if (particle.z < 0) particle.z = CONFIG.depth;

            const p = project(particle);
            if (p.x < -60 || p.x > width + 60 || p.y < -60 || p.y > height + 60) continue;

            const pulse = 0.82 + 0.28 * Math.sin(time * 8 + particle.phase);
            const coreRadius = particle.radius * p.scale * pulse;
            const glow = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, coreRadius * 5.2);
            glow.addColorStop(0, `rgba(${particle.color.join(",")}, ${0.32 * p.scale})`);
            glow.addColorStop(1, `rgba(${particle.color.join(",")}, 0)`);
            ctx.fillStyle = glow;
            ctx.beginPath();
            ctx.arc(p.x, p.y, coreRadius * 5.2, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = `rgba(${particle.color.join(",")}, ${0.55 + 0.45 * p.scale})`;
            ctx.beginPath();
            ctx.arc(p.x, p.y, Math.max(0.45, coreRadius), 0, Math.PI * 2);
            ctx.fill();
        }

        requestAnimationFrame(drawFrame);
    }

    window.addEventListener("mousemove", (event) => {
        pointer.x = event.clientX;
        pointer.y = event.clientY;
    });
    window.addEventListener("resize", () => {
        resize();
        createParticles();
    });

    resize();
    createParticles();
    requestAnimationFrame(drawFrame);
})();