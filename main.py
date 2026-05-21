# main.py
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Las Brujas | Historia, Magia y Misterio</title>
    <link href="https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@400;700;900&family=Cinzel:wght@400;600;700&family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&display=swap" rel="stylesheet">
    <style>
        :root {
            --ink: #0a0608;
            --parchment: #f0e6d0;
            --blood: #7a1c2e;
            --blood-bright: #a02540;
            --ember: #c45c1a;
            --gold: #c9a84c;
            --gold-pale: #e8d9a0;
            --moonlight: #e8e0d5;
            --sage: #4a6741;
            --violet: #3d1f5c;
            --violet-deep: #1e0e2e;
            --mist: rgba(230,215,200,0.06);
            --surface-1: rgba(15,10,22,.85);
            --surface-2: rgba(10,6,15,.6);
        }

        *, *::before, *::after { margin:0; padding:0; box-sizing:border-box; }
        html { scroll-behavior: smooth; }

        body {
            background-color: #04020a;
            color: var(--moonlight);
            font-family: 'EB Garamond', Georgia, serif;
            font-size: 18px;
            line-height: 1.8;
            overflow-x: hidden;
        }

        /* ── BACKGROUND TEXTURE ── */
        body::before {
            content:'';
            position:fixed; inset:0; z-index:0; pointer-events:none;
            background-image:
                radial-gradient(ellipse 120% 80% at 20% 10%, rgba(61,31,92,.25) 0%, transparent 55%),
                radial-gradient(ellipse 100% 60% at 80% 90%, rgba(122,28,46,.18) 0%, transparent 55%),
                url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)' opacity='0.03'/%3E%3C/svg%3E");
        }

        #particles {
            position: fixed; top: 0; left: 0;
            width: 100%; height: 100%;
            z-index: 0; pointer-events: none;
        }

        .moon-wrap {
            position: fixed; top: -60px; right: -60px;
            width: 300px; height: 300px;
            z-index: 1; pointer-events: none;
        }
        .moon-orb {
            width: 100%; height: 100%; border-radius: 50%;
            background: radial-gradient(circle at 38% 38%, #fff9e8 0%, #e8d99a 28%, #c9a84c 55%, #7a4a10 72%, transparent 80%);
            box-shadow: 0 0 80px 40px rgba(184,150,42,.15), 0 0 160px 80px rgba(184,150,42,.06);
            animation: moonPulse 10s ease-in-out infinite;
        }
        @keyframes moonPulse { 0%,100%{opacity:.22;transform:scale(1)} 50%{opacity:.32;transform:scale(1.05)} }

        /* ── NAV ── */
        nav {
            position: fixed; top:0; left:0; width:100%; z-index:999;
            background: linear-gradient(to bottom, rgba(4,2,10,0.97) 0%, rgba(4,2,10,0.0) 100%);
            padding: 0 5%;
        }
        nav ul { display:flex; justify-content:center; align-items:center; gap:0; list-style:none; padding: 20px 0 16px; flex-wrap:wrap; }
        nav li { position:relative; }
        nav a { color: rgba(200,180,150,0.6); text-decoration:none; font-family:'Cinzel', serif; font-size:.7rem; letter-spacing:.18em; text-transform:uppercase; padding: 6px 16px; transition: color .3s, text-shadow .3s; }
        nav a:hover { color: var(--gold); text-shadow: 0 0 20px rgba(201,168,76,.7); }
        nav li + li::before { content:'✦'; position:absolute; left:0; top:50%; transform:translateY(-50%); color:rgba(201,168,76,.2); font-size:.45rem; }

        /* ── HERO ── */
        .hero {
            position:relative; min-height:100vh;
            display:flex; flex-direction:column; justify-content:center; align-items:center;
            text-align:center; padding: 120px 8% 80px; overflow:hidden;
        }
        .hero-bg {
            position:absolute; inset:0;
            background:
                radial-gradient(ellipse 100% 70% at 50% 80%, rgba(61,31,92,.6) 0%, transparent 65%),
                radial-gradient(ellipse 70% 50% at 50% 15%, rgba(122,28,46,.25) 0%, transparent 60%),
                url('https://www.arbuturian.com/wp-content/uploads/2013/09/Three-Witches.png') center/cover no-repeat;
            filter: brightness(.3) saturate(.6); z-index:0;
        }
        .hero-content { position:relative; z-index:2; max-width:900px; }
        .hero-rune { display:block; font-size:1rem; letter-spacing:.6em; color: var(--gold); opacity:.8; margin-bottom:32px; animation: fadeUp .8s ease both; }
        .hero h1 { font-family:'Cinzel Decorative', serif; font-size: clamp(3.4rem,9vw,8rem); font-weight:900; color: var(--parchment); line-height:1.0; text-shadow: 0 0 80px rgba(201,168,76,.4), 0 0 160px rgba(122,28,46,.35), 0 4px 30px rgba(0,0,0,.8); animation: fadeUp .9s .15s ease both; letter-spacing:.03em; }
        .hero h1 span { color: var(--gold); display:inline-block; }
        .hero-subtitle { margin-top:30px; font-style:italic; font-size:1.15rem; color: rgba(230,215,200,.6); max-width:650px; margin-left:auto; margin-right:auto; animation: fadeUp 1s .3s ease both; line-height:2; }
        .hero-divider { margin: 40px auto; width:200px; height:1px; background: linear-gradient(to right, transparent, var(--gold), transparent); animation: fadeUp 1s .4s ease both; }
        .hero-scroll { animation: fadeUp 1s .55s ease both; font-family:'Cinzel', serif; font-size:.65rem; letter-spacing:.3em; text-transform:uppercase; color:rgba(201,168,76,.5); }
        .scroll-arrow { display:block; margin:12px auto 0; width:1px; height:55px; background:linear-gradient(to bottom, var(--gold), transparent); animation: scrollPulse 2.5s ease-in-out infinite; }
        @keyframes scrollPulse { 0%,100%{opacity:.25;transform:scaleY(1)} 50%{opacity:.85;transform:scaleY(1.2)} }
        @keyframes fadeUp { from{opacity:0;transform:translateY(32px)} to{opacity:1;transform:translateY(0)} }

        /* ── SECTIONS ── */
        section { position:relative; z-index:2; padding: 110px 8%; }
        section:nth-child(even) { background: rgba(10,6,15,.55); }
        section:nth-child(odd) { background: rgba(4,2,10,.35); }

        /* Section border accent */
        section::before {
            content:'';
            position:absolute; top:0; left:8%; right:8%;
            height:1px;
            background:linear-gradient(to right, transparent, rgba(201,168,76,.15), transparent);
        }

        .section-eyebrow { display:block; font-family:'Cinzel', serif; font-size:.62rem; letter-spacing:.4em; text-transform:uppercase; color: var(--gold); opacity:.8; text-align:center; margin-bottom:16px; }
        .section-title { font-family:'Cinzel Decorative', serif; font-size: clamp(1.9rem,4.5vw,3.4rem); color: var(--parchment); text-align:center; margin-bottom:18px; line-height:1.15; text-shadow: 0 0 50px rgba(201,168,76,.18); }
        .section-intro { text-align:center; max-width:700px; margin:0 auto 70px; color:rgba(230,215,200,.55); font-style:italic; font-size:1.08rem; line-height:2; }
        .ornament { text-align:center; color:var(--gold); opacity:.35; font-size:.85rem; letter-spacing:.5em; margin-bottom:60px; }

        /* ── CARDS ── */
        .cards { display:grid; grid-template-columns: repeat(auto-fit, minmax(290px,1fr)); gap:24px; }
        .card {
            background: var(--surface-1);
            border:1px solid rgba(201,168,76,.1);
            border-radius:3px; padding:36px 30px;
            transition: transform .45s cubic-bezier(.16,1,.3,1), box-shadow .45s, border-color .45s;
            position:relative; overflow:hidden;
        }
        .card::before { content:''; position:absolute; top:0; left:0; right:0; height:2px; background:linear-gradient(to right, transparent, rgba(201,168,76,.3), transparent); transform:scaleX(0); transition:transform .4s; }
        .card::after { content:''; position:absolute; inset:0; background:linear-gradient(135deg, rgba(201,168,76,.03) 0%, transparent 70%); pointer-events:none; }
        .card:hover { transform:translateY(-10px); box-shadow:0 25px 70px rgba(0,0,0,.6), 0 0 40px rgba(201,168,76,.07); border-color:rgba(201,168,76,.25); }
        .card:hover::before { transform:scaleX(1); }
        .card-icon { font-size:2rem; margin-bottom:18px; display:block; }
        .card h3 { font-family:'Cinzel', serif; color:var(--gold); margin-bottom:14px; font-size:1rem; letter-spacing:.07em; }
        .card p { color:rgba(220,210,195,.65); font-size:.95rem; line-height:1.9; }
        .card-tag { display:inline-block; margin-top:18px; font-family:'Cinzel', serif; font-size:.58rem; letter-spacing:.22em; text-transform:uppercase; color:var(--blood-bright); border:1px solid rgba(160,37,64,.35); padding:3px 10px; border-radius:2px; }

        /* ── TIMELINE ── */
        .timeline { max-width:820px; margin:0 auto; position:relative; }
        .timeline::before { content:''; position:absolute; left:22px; top:0; bottom:0; width:1px; background:linear-gradient(to bottom, transparent, rgba(201,168,76,.4), transparent); }
        .timeline-item { display:flex; gap:36px; padding:0 0 56px 72px; position:relative; }
        .timeline-dot { position:absolute; left:15px; top:8px; width:15px; height:15px; border-radius:50%; background:var(--blood); box-shadow:0 0 16px rgba(122,28,46,.9), 0 0 4px rgba(201,168,76,.5); border:2px solid rgba(201,168,76,.5); }
        .timeline-body { background:rgba(15,10,22,.75); border:1px solid rgba(201,168,76,.1); border-radius:3px; padding:30px 32px; flex:1; transition:border-color .3s; }
        .timeline-body:hover { border-color:rgba(201,168,76,.2); }
        .timeline-year { font-family:'Cinzel', serif; font-size:.68rem; letter-spacing:.28em; color:var(--gold); opacity:.85; display:block; margin-bottom:10px; }
        .timeline-body h3 { font-family:'Cinzel', serif; color:var(--parchment); font-size:1.05rem; margin-bottom:14px; }
        .timeline-body p { color:rgba(220,210,195,.68); font-size:.96rem; line-height:1.9; }

        /* ── QUOTE ── */
        .quote-block { max-width:740px; margin:90px auto; text-align:center; position:relative; padding:55px 44px; }
        .quote-block::before, .quote-block::after { content:''; position:absolute; left:50%; transform:translateX(-50%); width:140px; height:1px; background:linear-gradient(to right, transparent, rgba(201,168,76,.35), transparent); }
        .quote-block::before { top:0; }
        .quote-block::after { bottom:0; }
        .quote-mark { font-size:6rem; line-height:.4; color:rgba(201,168,76,.15); font-family:Georgia; display:block; margin-bottom:22px; }
        .quote-text { font-style:italic; font-size:1.32rem; color:rgba(230,215,200,.8); line-height:2; }
        .quote-attr { margin-top:24px; font-family:'Cinzel',serif; font-size:.68rem; letter-spacing:.22em; color:rgba(201,168,76,.55); }

        /* ── SPLIT LAYOUT ── */
        .split { display:grid; grid-template-columns:1fr 1fr; gap:64px; align-items:center; }
        .split.reverse { direction:rtl; }
        .split.reverse > * { direction:ltr; }
        .split-img { position:relative; border-radius:3px; overflow:hidden; aspect-ratio:4/5; }
        .split-img img { width:100%; height:100%; object-fit:cover; filter:saturate(.45) brightness(.65); transition:filter .7s; }
        .split:hover .split-img img { filter:saturate(.6) brightness(.78); }
        .split-img::after { content:''; position:absolute; inset:0; background:linear-gradient(to top, rgba(4,2,10,.75) 0%, transparent 55%); }
        .split-img-frame { position:absolute; inset:14px; border:1px solid rgba(201,168,76,.15); pointer-events:none; z-index:2; }
        .split-text h2 { font-family:'Cinzel Decorative',serif; font-size:clamp(1.5rem,3vw,2.5rem); color:var(--parchment); margin-bottom:22px; line-height:1.2; }
        .split-text p { color:rgba(220,210,195,.68); margin-bottom:18px; }
        .split-text .lead { color:rgba(220,210,195,.88); font-style:italic; font-size:1.1rem; line-height:2; }

        /* ── TABLE ── */
        .table-wrap { overflow-x:auto; border:1px solid rgba(201,168,76,.08); border-radius:3px; }
        table { width:100%; border-collapse:collapse; font-size:.93rem; }
        th { font-family:'Cinzel',serif; font-size:.62rem; letter-spacing:.22em; text-transform:uppercase; color:var(--gold); border-bottom:1px solid rgba(201,168,76,.2); padding:16px 22px; text-align:left; background:rgba(201,168,76,.04); }
        td { padding:14px 22px; border-bottom:1px solid rgba(201,168,76,.06); color:rgba(220,210,195,.72); vertical-align:top; }
        tr:last-child td { border-bottom:none; }
        tr:hover td { background:rgba(201,168,76,.03); }
        td:first-child { font-family:'Cinzel',serif; color:var(--parchment); font-size:.88rem; }

        /* ── HERBS ── */
        .herbs-grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(210px,1fr)); gap:20px; }
        .herb-card { background:rgba(74,103,65,.08); border:1px solid rgba(74,103,65,.25); border-radius:3px; padding:26px 22px; transition:all .35s cubic-bezier(.16,1,.3,1); }
        .herb-card:hover { background:rgba(74,103,65,.18); border-color:rgba(74,103,65,.55); transform:translateY(-5px); box-shadow:0 15px 40px rgba(0,0,0,.4); }
        .herb-name { font-family:'Cinzel',serif; color:#9fd990; font-size:.93rem; margin-bottom:8px; }
        .herb-latin { font-style:italic; font-size:.76rem; color:rgba(159,217,144,.45); margin-bottom:12px; display:block; }
        .herb-use { font-size:.87rem; color:rgba(200,220,195,.6); line-height:1.75; }

        /* ── ACCORDION ── */
        .accordion { max-width:800px; margin:0 auto; }
        .acc-item { border-bottom:1px solid rgba(201,168,76,.1); }
        .acc-header { width:100%; background:none; border:none; cursor:pointer; display:flex; justify-content:space-between; align-items:center; padding:24px 0; font-family:'Cinzel',serif; font-size:.93rem; color:var(--parchment); letter-spacing:.05em; text-align:left; transition:color .3s; }
        .acc-header:hover { color:var(--gold); }
        .acc-arrow { color:rgba(201,168,76,.4); font-size:.75rem; transition:transform .35s; }
        .acc-item.open .acc-arrow { transform:rotate(180deg); color:var(--gold); }
        .acc-body { display:none; padding:0 0 26px; color:rgba(220,210,195,.68); font-size:.96rem; line-height:1.95; }
        .acc-item.open .acc-body { display:block; }

        /* ── BESTIARY ── */
        .bestiary { display:grid; grid-template-columns:repeat(auto-fill,minmax(270px,1fr)); gap:22px; }
        .beast-card { background:rgba(122,28,46,.06); border:1px solid rgba(122,28,46,.18); border-radius:3px; padding:32px 28px; transition:all .4s cubic-bezier(.16,1,.3,1); position:relative; overflow:hidden; }
        .beast-card::after { content:''; position:absolute; inset:0; background:radial-gradient(ellipse at top, rgba(122,28,46,.07) 0%, transparent 70%); pointer-events:none; }
        .beast-card:hover { background:rgba(122,28,46,.13); border-color:rgba(122,28,46,.45); transform:translateY(-6px); box-shadow:0 18px 50px rgba(0,0,0,.5); }
        .beast-icon { font-size:2.4rem; margin-bottom:16px; display:block; }
        .beast-name { font-family:'Cinzel',serif; color:#d67a8a; font-size:1rem; margin-bottom:10px; }
        .beast-origin { font-size:.7rem; font-family:'Cinzel',serif; letter-spacing:.16em; color:rgba(214,122,138,.45); display:block; margin-bottom:14px; text-transform:uppercase; }
        .beast-desc { font-size:.91rem; color:rgba(220,200,205,.62); line-height:1.82; }

        /* ── CONCEPTS ── */
        .concept-list { max-width:740px; margin:0 auto; }
        .concept-item { display:flex; gap:28px; align-items:flex-start; padding:28px 0; border-bottom:1px solid rgba(201,168,76,.07); }
        .concept-num { font-family:'Cinzel Decorative',serif; font-size:1.7rem; color:rgba(201,168,76,.18); line-height:1; flex-shrink:0; width:46px; }
        .concept-text h4 { font-family:'Cinzel',serif; color:var(--parchment); margin-bottom:10px; font-size:1rem; }
        .concept-text p { color:rgba(220,210,195,.62); font-size:.94rem; line-height:1.88; }

        /* ── DIOSAS SECTION ── */
        .goddess-grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(280px,1fr)); gap:24px; }
        .goddess-card { background:rgba(61,31,92,.12); border:1px solid rgba(61,31,92,.35); border-radius:3px; padding:34px 28px; transition:all .4s cubic-bezier(.16,1,.3,1); position:relative; overflow:hidden; }
        .goddess-card::before { content:''; position:absolute; top:0; left:0; right:0; height:1px; background:linear-gradient(to right, transparent, rgba(147,100,220,.4), transparent); }
        .goddess-card:hover { background:rgba(61,31,92,.22); border-color:rgba(147,100,220,.4); transform:translateY(-7px); box-shadow:0 20px 55px rgba(0,0,0,.5), 0 0 30px rgba(61,31,92,.3); }
        .goddess-icon { font-size:2.2rem; margin-bottom:16px; display:block; }
        .goddess-name { font-family:'Cinzel',serif; color:#b08ce8; font-size:1.05rem; margin-bottom:6px; }
        .goddess-origin { font-size:.68rem; font-family:'Cinzel',serif; letter-spacing:.18em; color:rgba(176,140,232,.45); display:block; margin-bottom:14px; text-transform:uppercase; }
        .goddess-desc { font-size:.92rem; color:rgba(215,205,235,.62); line-height:1.85; }

        /* ── TRADICIONES SECTION ── */
        .traditions-grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(300px,1fr)); gap:24px; }
        .tradition-card { background:rgba(15,10,22,.7); border:1px solid rgba(201,168,76,.08); border-left:3px solid rgba(201,168,76,.4); border-radius:0 3px 3px 0; padding:30px 28px; transition:all .35s; }
        .tradition-card:hover { background:rgba(20,14,30,.9); border-left-color:var(--gold); transform:translateX(6px); }
        .tradition-name { font-family:'Cinzel',serif; color:var(--gold); font-size:1rem; margin-bottom:8px; letter-spacing:.06em; }
        .tradition-region { font-size:.7rem; font-family:'Cinzel',serif; letter-spacing:.18em; color:rgba(201,168,76,.5); display:block; margin-bottom:14px; text-transform:uppercase; }
        .tradition-desc { font-size:.93rem; color:rgba(220,210,195,.65); line-height:1.88; }

        /* ── STATS BAR ── */
        .stats-row { display:grid; grid-template-columns:repeat(auto-fit, minmax(180px,1fr)); gap:2px; margin:60px 0; background:rgba(201,168,76,.05); border:1px solid rgba(201,168,76,.1); border-radius:3px; overflow:hidden; }
        .stat-box { padding:36px 28px; text-align:center; background:rgba(15,10,22,.6); transition:background .3s; }
        .stat-box:hover { background:rgba(201,168,76,.05); }
        .stat-num { font-family:'Cinzel Decorative',serif; font-size:clamp(2rem,4vw,3.2rem); color:var(--gold); display:block; line-height:1; margin-bottom:12px; text-shadow:0 0 30px rgba(201,168,76,.35); }
        .stat-label { font-family:'Cinzel',serif; font-size:.62rem; letter-spacing:.25em; text-transform:uppercase; color:rgba(201,168,76,.55); }

        /* ── FOOTER ── */
        footer { position:relative; z-index:2; background:rgba(2,1,5,1); border-top:1px solid rgba(201,168,76,.08); padding:80px 8% 55px; text-align:center; }
        .footer-sigil { font-size:2.8rem; margin-bottom:24px; opacity:.35; display:block; letter-spacing:.3em; }
        .footer-brand { font-family:'Cinzel Decorative',serif; font-size:1.4rem; color:rgba(201,168,76,.45); letter-spacing:.12em; }
        .footer-divider { margin:30px auto; width:120px; height:1px; background:linear-gradient(to right, transparent, rgba(201,168,76,.25), transparent); }
        .footer-links { display:flex; justify-content:center; gap:28px; flex-wrap:wrap; list-style:none; margin-bottom:40px; }
        .footer-links a { font-family:'Cinzel',serif; font-size:.62rem; letter-spacing:.22em; text-transform:uppercase; color:rgba(200,180,150,.35); text-decoration:none; transition:color .3s; }
        .footer-links a:hover { color:var(--gold); }
        .footer-copy { color:rgba(150,140,130,.3); font-size:.8rem; font-style:italic; max-width:600px; margin:0 auto; line-height:1.8; }

        /* ── PROGRESS BARS ── */
        .progress-section { margin:48px 0; }
        .progress-item { margin-bottom:22px; }
        .progress-label { font-family:'Cinzel',serif; font-size:.72rem; letter-spacing:.18em; text-transform:uppercase; color:rgba(201,168,76,.7); margin-bottom:8px; display:flex; justify-content:space-between; }
        .progress-track { height:3px; background:rgba(201,168,76,.1); border-radius:2px; overflow:hidden; }
        .progress-fill { height:100%; background:linear-gradient(to right, var(--blood), var(--gold)); border-radius:2px; transform:scaleX(0); transform-origin:left; transition:transform 1.2s cubic-bezier(.16,1,.3,1); }
        .progress-item.visible .progress-fill { transform:scaleX(1); }

        /* ── RESPONSIVE ── */
        @media(max-width:900px) { .split { grid-template-columns:1fr; gap:40px; } .split.reverse { direction:ltr; } .split-img { aspect-ratio:16/9; } .stats-row { grid-template-columns:1fr 1fr; } }
        @media(max-width:600px) { section { padding:75px 6%; } .hero { padding:100px 6% 60px; } .stats-row { grid-template-columns:1fr 1fr; } }
    </style>
</head>
<body>

<canvas id="particles"></canvas>
<div class="moon-wrap"><div class="moon-orb"></div></div>

<nav>
    <ul>
        <li><a href="#inicio">Inicio</a></li>
        <li><a href="#historia">Historia</a></li>
        <li><a href="#diosas">Diosas</a></li>
        <li><a href="#cazas">La Caza</a></li>
        <li><a href="#tradiciones">Tradiciones</a></li>
        <li><a href="#sabbats">Sabbats</a></li>
        <li><a href="#herbolaria">Herbolaria</a></li>
        <li><a href="#rituales">Rituales</a></li>
        <li><a href="#bestiario">Bestiario</a></li>
        <li><a href="#subculturas">Hoy</a></li>
        <li><a href="#folklore">Folklore</a></li>
        <li><a href="#simbolos">Símbolos</a></li>
    </ul>
</nav>

<!-- ══════════════════════════════════════════════ HERO -->
<section class="hero" id="inicio">
    <div class="hero-bg"></div>
    <div class="hero-content">
        <span class="hero-rune">☽ · · · ✦ · · · ☾</span>
        <h1>Las <span>Brujas</span></h1>
        <p class="hero-subtitle">Historia, magia, persecución y renacimiento. Un viaje por siglos de sabiduría oculta, rituales sagrados y la figura más temida y fascinante de la humanidad.</p>
        <div class="hero-divider"></div>
        <span class="hero-scroll">Desciende al misterio</span>
        <span class="scroll-arrow"></span>
    </div>
</section>

<!-- ══════════════════════════════════════════════ HISTORIA -->
<section id="historia">
    <span class="section-eyebrow">Los orígenes</span>
    <h2 class="section-title">Historia de la Brujería</h2>
    <p class="section-intro">Antes de que la palabra "bruja" existiera, las mujeres que sanaban, predecían y guiaban eran veneradas. La persecución vino después.</p>
    <div class="ornament">— ✦ —</div>

    <div class="split" style="margin-bottom:80px;">
        <div class="split-img">
            <div class="split-img-frame"></div>
            <img src="https://lirp.cdn-website.com/0323302c/dms3rep/multi/opt/greek-goddess-medea-anicent-witchcraft-640w.jpeg" alt="Medea, bruja de la mitología griega">
        </div>
        <div class="split-text">
            <h2>Las Primeras Guardianas</h2>
            <p class="lead">Mucho antes del cristianismo, en toda Europa existían mujeres que actuaban como intermediarias entre el mundo de los vivos y el de los espíritus.</p>
            <p>En la Grecia antigua, las <em>pharmakéiai</em> conocían el poder de las plantas. En la tradición celta, las druidas femeninas dominaban la adivinación y la curación. En el mundo eslavo, las <em>znakharka</em> protegían aldeas enteras con sus conocimientos de hierbas y conjuros.</p>
            <p>Estas mujeres no eran temidas, sino reverenciadas. Su conocimiento de la naturaleza, los ciclos lunares y las plantas medicinales era esencial para la supervivencia de sus comunidades.</p>
        </div>
    </div>

    <div class="cards">
        <div class="card">
            <span class="card-icon">🌿</span>
            <h3>La Curandera</h3>
            <p>La mayoría de las acusadas de brujería eran simplemente sanadoras populares. Conocían remedios herbales transmitidos por generaciones: el sauce para el dolor, la valeriana para el insomnio, la mandrágora para el parto.</p>
            <span class="card-tag">Edad Media</span>
        </div>
        <div class="card">
            <span class="card-icon">⚡</span>
            <h3>Paganismo y Naturaleza</h3>
            <p>Las religiones precristianas celebraban solsticios, equinoccios y los ciclos lunares. Muchas prácticas que serían luego satanizadas eran simplemente rituales agrarios de fertilidad y gratitud.</p>
            <span class="card-tag">Pre-cristiano</span>
        </div>
        <div class="card">
            <span class="card-icon">📿</span>
            <h3>La Partera</h3>
            <p>Las comadronas conocían los secretos del nacimiento, la muerte y los ciclos femeninos. Esta sabiduría corporal fue especialmente temida por la Iglesia, que veía el dolor del parto como castigo divino.</p>
            <span class="card-tag">Bajo Medievo</span>
        </div>
        <div class="card">
            <span class="card-icon">🔮</span>
            <h3>La Adivina</h3>
            <p>Desde Casandra hasta la Pitia de Delfos, las mujeres con capacidades proféticas ocupaban un lugar central en la religiosidad antigua. La Iglesia medieval convirtió este don en herramienta del demonio.</p>
            <span class="card-tag">Antigüedad</span>
        </div>
        <div class="card">
            <span class="card-icon">🌙</span>
            <h3>El Culto Lunar</h3>
            <p>Las antiguas diosas de la luna —Hécate, Diana, Selene— presidían la magia nocturna. Sus sacerdotisas realizaban rituales en plena noche, lo que despertó desconfianza en las autoridades patriarcales.</p>
            <span class="card-tag">Mundo Clásico</span>
        </div>
        <div class="card">
            <span class="card-icon">🏔️</span>
            <h3>Las Vólvur Escandinavas</h3>
            <p>En Escandinavia, las <em>vǫlur</em> (videntes) eran figuras respetadas que viajaban de aldea en aldea realizando el <em>seiðr</em>, una forma de magia que incluso los dioses practicaban. Odín mismo aprendió la magia femenina de la diosa Freyja.</p>
            <span class="card-tag">Vikingo</span>
        </div>
    </div>

    <div class="quote-block">
        <span class="quote-mark">"</span>
        <p class="quote-text">No permitirás que viva la hechicera.</p>
        <p class="quote-attr">— Éxodo 22:18, el versículo que justificó siglos de persecución</p>
    </div>
</section>

<!-- ══════════════════════════════════════════════ DIOSAS -->
<section id="diosas">
    <span class="section-eyebrow">Lo divino femenino</span>
    <h2 class="section-title">Diosas de la Brujería</h2>
    <p class="section-intro">A través de los siglos y las culturas, las brujas han venerado a diosas que encarnan los poderes de la magia, la noche, la muerte y el renacimiento.</p>
    <div class="ornament">— ✦ —</div>

    <div class="goddess-grid">
        <div class="goddess-card">
            <span class="goddess-icon">🔦</span>
            <div class="goddess-name">Hécate</div>
            <span class="goddess-origin">Grecia · Diosa de las encrucijadas</span>
            <p class="goddess-desc">Reina de los fantasmas y la magia. Se la invocaba en las encrucijadas durante la luna nueva, dejando ofrendas de miel, huevos y ajo. Guardiana del umbral entre los mundos de los vivos y los muertos. Triple diosa: cielo, tierra e inframundo. Sus antorchas iluminan el camino en la oscuridad.</p>
        </div>
        <div class="goddess-card">
            <span class="goddess-icon">🌑</span>
            <div class="goddess-name">Lilith</div>
            <span class="goddess-origin">Mesopotamia / Hebreo · Primer espíritu nocturno</span>
            <p class="goddess-desc">Figura compleja reinterpretada a lo largo de los siglos. En los textos medievales judíos (Alfabeto de Ben Sira), es la primera esposa de Adán que se negó a someterse. Símbolo de la mujer que elige su libertad sobre la sumisión. En la tradición moderna es patrona de la autonomía femenina y la magia oscura.</p>
        </div>
        <div class="goddess-card">
            <span class="goddess-icon">🐍</span>
            <div class="goddess-name">Circe</div>
            <span class="goddess-origin">Grecia · Maga inmortal</span>
            <p class="goddess-desc">Hija del Sol y la Océanide Persis. Domina la <em>pharmakon</em>: la ambivalente sustancia que sana o transforma. En la Odisea convierte a los hombres en cerdos —metáfora de revelar su naturaleza verdadera. Madeline Miller reimagina su historia en la novela homónima (2018), convirtiéndola en símbolo de empoderamiento.</p>
        </div>
        <div class="goddess-card">
            <span class="goddess-icon">🌿</span>
            <div class="goddess-name">Diana / Artemisa</div>
            <span class="goddess-origin">Roma / Grecia · Señora de la cacería y la luna</span>
            <p class="goddess-desc">Protectora de los bosques y guardiana de las mujeres en el parto. En la <em>stregheria</em> italiana, Diana es la diosa suprema de las brujas, madre de la luna. Charles Leland registró en 1899 tradiciones populares del sur de Italia donde Diana enviaba a su hija Aradia a la Tierra para enseñar la magia a los oprimidos.</p>
        </div>
        <div class="goddess-card">
            <span class="goddess-icon">🌾</span>
            <div class="goddess-name">Perséfone</div>
            <span class="goddess-origin">Grecia · Reina del inframundo</span>
            <p class="goddess-desc">Su rapto por Hades y el luto de Deméter explican las estaciones. Reina del inframundo durante el invierno; diosa de la primavera en su retorno. Evocada en rituales de los misterios eleusinos durante 2.000 años. En la brujería moderna, su ciclo representa la muerte y el renacimiento que subyacen a toda magia de transformación.</p>
        </div>
        <div class="goddess-card">
            <span class="goddess-icon">🐦‍⬛</span>
            <div class="goddess-name">La Morrigán</div>
            <span class="goddess-origin">Irlanda · Diosa triple de la guerra y la muerte</span>
            <p class="goddess-desc">Triple diosa celta que se manifiesta como cuervo en los campos de batalla. Sus tres aspectos —Badb, Macha y Nemain— presiden la soberanía, la profecía y el destino. Aparece a los guerreros celtas para anunciar su muerte o concederles victoria. En la brujería moderna es invocada en rituales de protección y trabajo con los ancestros.</p>
        </div>
    </div>
</section>

<!-- ══════════════════════════════════════════════ CAZA -->
<section id="cazas">
    <span class="section-eyebrow">Los siglos del terror</span>
    <h2 class="section-title">La Caza de Brujas</h2>
    <p class="section-intro">Entre 1450 y 1750, entre 40.000 y 60.000 personas fueron ejecutadas en Europa acusadas de brujería. El 75–80% eran mujeres.</p>
    <div class="ornament">— ✦ —</div>

    <!-- STATS -->
    <div class="stats-row">
        <div class="stat-box">
            <span class="stat-num">~50.000</span>
            <span class="stat-label">Ejecutados en Europa</span>
        </div>
        <div class="stat-box">
            <span class="stat-num">80%</span>
            <span class="stat-label">Eran mujeres</span>
        </div>
        <div class="stat-box">
            <span class="stat-num">300</span>
            <span class="stat-label">Años de persecución</span>
        </div>
        <div class="stat-box">
            <span class="stat-num">3.837</span>
            <span class="stat-label">Exonerados en Escocia (2022)</span>
        </div>
    </div>

    <div class="timeline">
        <div class="timeline-item">
            <div class="timeline-dot"></div>
            <div class="timeline-body">
                <span class="timeline-year">1258</span>
                <h3>La Bula Papal</h3>
                <p>El Papa Alejandro IV prohíbe a la Inquisición investigar casos de brujería simple, pero abre la puerta cuando se asocia con herejía. Esta distinción se erosionará rápidamente en las décadas siguientes.</p>
            </div>
        </div>
        <div class="timeline-item">
            <div class="timeline-dot"></div>
            <div class="timeline-body">
                <span class="timeline-year">1484</span>
                <h3>Summis Desiderantes</h3>
                <p>El Papa Inocencio VIII emite la bula que declara que brujos y brujas causan daño real a través del poder de Satanás. Esto legitima la persecución institucional en toda Europa católica.</p>
            </div>
        </div>
        <div class="timeline-item">
            <div class="timeline-dot"></div>
            <div class="timeline-body">
                <span class="timeline-year">1487</span>
                <h3>Malleus Maleficarum</h3>
                <p>Heinrich Kramer publica el "Martillo de las Brujas", un manual de identificación y tortura. Afirma que las mujeres son más susceptibles a la brujería por su naturaleza "débil" e inconstante. Fue uno de los libros más reimpresos del siglo XV, con al menos 14 ediciones antes de 1520.</p>
            </div>
        </div>
        <div class="timeline-item">
            <div class="timeline-dot"></div>
            <div class="timeline-body">
                <span class="timeline-year">1532 – 1563</span>
                <h3>Codificación Legal</h3>
                <p>La <em>Constitutio Criminalis Carolina</em> convierte la brujería dañina en delito capital. En 1563, Johann Weyer publica <em>De Praestigiis Daemonum</em>, el primer intento médico de refutar la caza de brujas, argumentando que las "brujas" eran mujeres enfermas que necesitaban atención, no castigo.</p>
            </div>
        </div>
        <div class="timeline-item">
            <div class="timeline-dot"></div>
            <div class="timeline-body">
                <span class="timeline-year">1609 – 1610</span>
                <h3>El Aquelarre de Zugarramurdi</h3>
                <p>La Inquisición española procesa a más de 300 personas en el País Vasco. El inquisidor Alonso de Salazar investiga y concluye que no hay evidencia real de ningún crimen sobrenatural. Su informe —que declaró que la brujería era una ilusión— fue un hito en el escepticismo institucional. España tuvo una de las tasas de ejecución más bajas de Europa.</p>
            </div>
        </div>
        <div class="timeline-item">
            <div class="timeline-dot"></div>
            <div class="timeline-body">
                <span class="timeline-year">1692</span>
                <h3>Salem, Massachusetts</h3>
                <p>En el asentamiento puritano de Salem, la histeria colectiva derivó en 19 ejecuciones por horca y la muerte en prisión de varias personas. Los acusadores eran principalmente jóvenes adolescentes. Algunas hipótesis modernas sugieren que el cornezuelo de centeno —un hongo con efectos alucinógenos— pudo causar los síntomas originales. Décadas después, el gobernador reconoció públicamente el error.</p>
            </div>
        </div>
        <div class="timeline-item">
            <div class="timeline-dot"></div>
            <div class="timeline-body">
                <span class="timeline-year">1736</span>
                <h3>Fin Legal en Gran Bretaña</h3>
                <p>El Witchcraft Act de 1736 derogó las leyes que permitían ejecutar por brujería en Inglaterra y Escocia. Sin embargo, la última persona encarcelada bajo una ley de brujería en Gran Bretaña fue Helen Duncan en 1944, acusada de fraude por sus sesiones espiritistas.</p>
            </div>
        </div>
        <div class="timeline-item">
            <div class="timeline-dot"></div>
            <div class="timeline-body">
                <span class="timeline-year">2022</span>
                <h3>Rehabilitaciones Tardías</h3>
                <p>Escocia aprobó la "Ley de Perdón de Brujas", exonerando póstumamente a las 3.837 personas condenadas entre los siglos XVI y XVIII. La mayoría eran mujeres pobres. El reconocimiento tardío de uno de los femicidios más grandes de la historia occidental.</p>
            </div>
        </div>
    </div>

    <div class="quote-block">
        <span class="quote-mark">"</span>
        <p class="quote-text">La caza de brujas no fue sobre magia. Fue sobre el control de la mujer, su cuerpo y su conocimiento.</p>
        <p class="quote-attr">— Silvia Federici, Calibán y la Bruja, 2004</p>
    </div>
</section>

<!-- ══════════════════════════════════════════════ TRADICIONES -->
<section id="tradiciones">
    <span class="section-eyebrow">Corrientes del mundo</span>
    <h2 class="section-title">Tradiciones de Brujería</h2>
    <p class="section-intro">La brujería no es monolítica. Cada cultura y región ha desarrollado sus propias corrientes, con distintos dioses, herramientas, filosofías y prácticas.</p>
    <div class="ornament">— ✦ —</div>

    <div class="traditions-grid">
        <div class="tradition-card">
            <div class="tradition-name">Wicca</div>
            <span class="tradition-region">Reino Unido · 1954</span>
            <p class="tradition-desc">Fundada por Gerald Gardner, es la corriente más estructurada. Venera a la Diosa y el Dios cornudo. Opera en covens con iniciación en tres grados. Integró rituales herméticos, masónicos y folclóricos. Hoy existen múltiples ramas: Gardneriana, Alexandriana, Diánica, Seax-Wicca.</p>
        </div>
        <div class="tradition-card">
            <div class="tradition-name">Brujería Tradicional</div>
            <span class="tradition-region">Europa · Pre-wiccana</span>
            <p class="tradition-desc">Conjunto de prácticas folclóricas previas a la Wicca. Enfatiza el trabajo con la tierra, los ancestros y los espíritus locales antes que con deidades universales. Andrew Chumbley y Robert Cochrane son referentes del revivalismo moderno. Más oscura e individualista que la Wicca.</p>
        </div>
        <div class="tradition-card">
            <div class="tradition-name">Stregheria</div>
            <span class="tradition-region">Italia · Tradición ancestral</span>
            <p class="tradition-desc">Brujería folklórica italiana documentada por Charles Leland en <em>Aradia</em> (1899). Veneran a Diana y Aradia. Preserva rituales paganos preromanos. Raven Grimassi la sistematizó en el siglo XX, aunque su autenticidad histórica es debatida.</p>
        </div>
        <div class="tradition-card">
            <div class="tradition-name">Brujería de Chiloé</div>
            <span class="tradition-region">Chile · América del Sur</span>
            <p class="tradition-desc">El sistema de brujería más complejo de América del Sur. La <em>Recta Provincia</em> es la sociedad secreta que gobierna a los brujos. Incluye el <em>Imbunche</em> (guardián), el <em>Trauco</em> (espíritu del bosque), el <em>Invunche</em> y el barco fantasma <em>Caleuche</em>.</p>
        </div>
        <div class="tradition-card">
            <div class="tradition-name">Candomblé y Umbanda</div>
            <span class="tradition-region">Brasil · Afro-brasileño</span>
            <p class="tradition-desc">Religiones afrobrasileñas que fusionan tradiciones yoruba, catolicismo y espiritismo. Los <em>orixás</em> son divinidades que se manifiestan a través del trance y la posesión. Exú y Pomba Gira son entidades ligadas a la magia del deseo y la encrucijada.</p>
        </div>
        <div class="tradition-card">
            <div class="tradition-name">Hoodoo</div>
            <span class="tradition-region">Sur de EE.UU. · Afroamericano</span>
            <p class="tradition-desc">Práctica mágica folk afroamericana del sur de Estados Unidos. Combina tradiciones africanas occidentales, influencias nativas americanas y el Evangelio cristiano. Utiliza raíces, aceites, velas y muñecos de ropa. No es lo mismo que el Vudú haitiano o el Vodou.</p>
        </div>
        <div class="tradition-card">
            <div class="tradition-name">Seiðr / Magia Nórdica</div>
            <span class="tradition-region">Escandinavia · Vikingo</span>
            <p class="tradition-desc">Práctica chamánica nórdica de profecía y transformación. Las <em>vǫlur</em> se sentaban en plataformas elevadas y caían en trance para visitar los Nueve Mundos. Freyja le enseñó el seiðr a Odín. El revivalismo moderno se llama <em>Ásatrú</em>.</p>
        </div>
        <div class="tradition-card">
            <div class="tradition-name">Brujería Sigil / Chaos Magick</div>
            <span class="tradition-region">Global · Siglo XX–XXI</span>
            <p class="tradition-desc">Corriente posmoderna fundada por Peter Carroll en los años 70. Rechaza el dogma: cualquier sistema mágico funciona si el practicante cree en él. Enfocada en la creación de sigilos y el trabajo con la probabilidad. Popular en comunidades online y entre jóvenes practicantes.</p>
        </div>
    </div>
</section>

<!-- ══════════════════════════════════════════════ SABBATS -->
<section id="sabbats">
    <span class="section-eyebrow">La Rueda del Año</span>
    <h2 class="section-title">Los Ocho Sabbats</h2>
    <p class="section-intro">En las tradiciones paganas y wiccanas, el año está dividido en ocho festividades que marcan los solsticios, los equinoccios y los puntos intermedios entre ellos.</p>
    <div class="ornament">— ✦ —</div>

    <div class="table-wrap">
        <table>
            <thead>
                <tr>
                    <th>Sabbat</th>
                    <th>Fecha</th>
                    <th>Significado</th>
                    <th>Legado</th>
                </tr>
            </thead>
            <tbody>
                <tr><td>Samhain</td><td>31 oct – 1 nov</td><td>El velo entre los mundos se adelgaza. Honrar a los ancestros y los muertos.</td><td>Origen del Halloween moderno; festividad celta del fin de la cosecha.</td></tr>
                <tr><td>Yule</td><td>20–23 diciembre</td><td>El renacimiento del Sol. La noche más larga del año.</td><td>Muchos rituales navideños (árbol, velas, yule log) tienen raíces en Yule.</td></tr>
                <tr><td>Imbolc</td><td>1–2 febrero</td><td>Las primeras señales de primavera. Purificación y renovación.</td><td>Festividad de la diosa Brighid en Irlanda. Origen del Día de la Candelaria.</td></tr>
                <tr><td>Ostara</td><td>20–23 marzo</td><td>Balance entre día y noche. Fertilidad, nuevos comienzos.</td><td>Los huevos de Pascua y el conejo provienen de ritos de fertilidad de esta festividad.</td></tr>
                <tr><td>Beltane</td><td>1 mayo</td><td>El fuego de la vida. Fertilidad, amor, unión.</td><td>Hogueras rituales en Irlanda y Escocia. Origen del palo de Mayo.</td></tr>
                <tr><td>Litha</td><td>20–23 junio</td><td>El punto máximo del Sol. Plenitud y abundancia.</td><td>Stonehenge se alinea con el amanecer solsticial. Hogueras de San Juan.</td></tr>
                <tr><td>Lughnasadh</td><td>1–2 agosto</td><td>Primera cosecha. Gratitud, sacrificio y abundancia.</td><td>Pan ritual elaborado con el primer grano. El dios solar comienza su descenso.</td></tr>
                <tr><td>Mabon</td><td>20–23 septiembre</td><td>Segunda cosecha. Balance, reflexión, preparación para el invierno.</td><td>El equivalente pagano del Día de Acción de Gracias en muchas culturas.</td></tr>
            </tbody>
        </table>
    </div>
</section>

<!-- ══════════════════════════════════════════════ HERBOLARIA -->
<section id="herbolaria">
    <span class="section-eyebrow">La Botica de la Bruja</span>
    <h2 class="section-title">Herbolaria Mágica</h2>
    <p class="section-intro">El conocimiento de las plantas era la medicina de las brujas. Muchas hierbas consideradas "mágicas" contienen principios activos que hoy reconoce la farmacología.</p>
    <div class="ornament">— ✦ —</div>

    <div class="herbs-grid">
        <div class="herb-card">
            <div class="herb-name">🌿 Mandrágora</div>
            <span class="herb-latin">Mandragora officinarum</span>
            <p class="herb-use">La raíz más temida. Sus alcaloides (escopolamina, atropina) causan alucinaciones. Usada en ungüentos para "vuelos" rituales. La raíz bifurcada se asemeja a un cuerpo humano, lo que aumentó su aura mística.</p>
        </div>
        <div class="herb-card">
            <div class="herb-name">🌿 Belladona</div>
            <span class="herb-latin">Atropa belladonna</span>
            <p class="herb-use">Nombre dado por dilatar pupilas. Contiene atropina y escopolamina. Ingrediente principal del legendario "ungüento volador" de las brujas. Extremadamente tóxica.</p>
        </div>
        <div class="herb-card">
            <div class="herb-name">🌿 Beleño Negro</div>
            <span class="herb-latin">Hyoscyamus niger</span>
            <p class="herb-use">Mencionado en el Malleus Maleficarum. Produce estados disociativos. Los griegos lo usaban en ritos de Hécate. Junto a la belladona y la mandrágora forma la "Trinidad Oscura" de la herbolaria mágica.</p>
        </div>
        <div class="herb-card">
            <div class="herb-name">🌿 Acónito</div>
            <span class="herb-latin">Aconitum napellus</span>
            <p class="herb-use">"Veneno de la madrastra". Planta extremadamente tóxica. Mitología: nació de la baba del Cerbero cuando Heracles lo sacó del inframundo. Asociada con Hécate y Medea.</p>
        </div>
        <div class="herb-card">
            <div class="herb-name">🌸 Artemisa</div>
            <span class="herb-latin">Artemisia vulgaris</span>
            <p class="herb-use">Consagrada a Artemisa/Diana. Usada para intensificar sueños lúcidos y adivinación. Emenagoga. Quemada para limpiezas espirituales. Llamada "la madre de todas las hierbas" en la tradición anglosajona.</p>
        </div>
        <div class="herb-card">
            <div class="herb-name">🌸 Valeriana</div>
            <span class="herb-latin">Valeriana officinalis</span>
            <p class="herb-use">Sedante natural. Se decía que las brujas la usaban para atraer animales y gatos. Sus propiedades ansiolíticas están científicamente comprobadas. En rituales: protección y sueño profético.</p>
        </div>
        <div class="herb-card">
            <div class="herb-name">🌱 Salvia</div>
            <span class="herb-latin">Salvia officinalis</span>
            <p class="herb-use">Del latín <em>salvare</em>: salvar. Purificadora y curativa. Usada en smudging para limpiar espacios de energías negativas. Los romanos la recolectaban con rituales específicos.</p>
        </div>
        <div class="herb-card">
            <div class="herb-name">🌱 Verbena</div>
            <span class="herb-latin">Verbena officinalis</span>
            <p class="herb-use">"Hierba sagrada" de los druidas. Protección contra mal de ojo. Los romanos la usaban en altares para purificar antes de sacrificios. Recolectada en noches de luna llena con rituales precisos.</p>
        </div>
        <div class="herb-card">
            <div class="herb-name">🍄 Hongos Sagrados</div>
            <span class="herb-latin">Psilocybe, Amanita</span>
            <p class="herb-use">La <em>Amanita muscaria</em> aparece en ilustraciones de aquelarres. Muchos historiadores creen que el "vuelo de las brujas" era una metáfora de sus efectos psicoactivos, inducidos por absorción transdérmica.</p>
        </div>
        <div class="herb-card">
            <div class="herb-name">🌾 Cornezuelo</div>
            <span class="herb-latin">Claviceps purpurea</span>
            <p class="herb-use">Hongo parásito del centeno. Contiene precursores del LSD. Muchos historiadores creen que los episodios de "posesión" de Salem fueron intoxicaciones por este hongo, al contaminar el pan del pueblo.</p>
        </div>
        <div class="herb-card">
            <div class="herb-name">🌿 Romero</div>
            <span class="herb-latin">Salvia rosmarinus</span>
            <p class="herb-use">Memoria, fidelidad y protección. Quemado en funerales y rituales de purificación. Propiedades antiinflamatorias y neuroprotectoras comprobadas. "Para ti es el romero" en el lenguaje de las flores medievales.</p>
        </div>
        <div class="herb-card">
            <div class="herb-name">🌸 Lavanda</div>
            <span class="herb-latin">Lavandula angustifolia</span>
            <p class="herb-use">Pureza, amor y paz. Usada en rituales de amor y sueño profético. El aceite esencial tiene efectos ansiolíticos demostrados. En rituales medievales se mezclaba con la ropa para proteger del mal de ojo.</p>
        </div>
    </div>
</section>

<!-- ══════════════════════════════════════════════ RITUALES -->
<section id="rituales">
    <span class="section-eyebrow">Prácticas sagradas</span>
    <h2 class="section-title">Magia y Rituales</h2>
    <p class="section-intro">Los rituales de la brujería tradicional son prácticas estructuradas para enfocarse en intenciones, conectar con fuerzas naturales y transformar el estado interno del practicante.</p>
    <div class="ornament">— ✦ —</div>

    <div class="split reverse" style="margin-bottom:80px;">
        <div class="split-img">
            <div class="split-img-frame"></div>
            <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/f/f8/John_William_Waterhouse_-_Magic_Circle.JPG/250px-John_William_Waterhouse_-_Magic_Circle.JPG" alt="El Círculo Mágico, John William Waterhouse 1886">
        </div>
        <div class="split-text">
            <h2>El Círculo Mágico</h2>
            <p class="lead">El ritual más fundamental: trazar un círculo para crear un espacio sagrado entre mundos, protegido y liminal.</p>
            <p>En las tradiciones wiccanas, el círculo se traza en el sentido de las agujas del reloj (<em>deosil</em>) para invitar energía positiva, y se abre al contrario (<em>widdershins</em>) al finalizar. Se invocan los cuatro elementos en las cuatro direcciones: Tierra al Norte, Fuego al Sur, Aire al Este, Agua al Oeste.</p>
            <p>Esta práctica tiene paralelos en múltiples tradiciones: los mandalas tibetanos, los círculos de los chamanes siberianos y los círculos de sal del catolicismo popular latinoamericano.</p>
        </div>
    </div>

    <div class="accordion">
        <div class="acc-item">
            <button class="acc-header" onclick="toggleAcc(this)">🕯 Magia con Velas <span class="acc-arrow">▾</span></button>
            <div class="acc-body"><p>Una de las formas de magia más accesibles y antiguas. Cada color corresponde a una intención: <strong style="color:rgba(230,215,200,.9)">blanco</strong> para pureza; <strong style="color:rgba(230,215,200,.9)">negro</strong> para protección y destierro; <strong style="color:#c9515b">rojo</strong> para pasión; <strong style="color:#5f9e50">verde</strong> para prosperidad; <strong style="color:#5b7ec9">azul</strong> para paz y comunicación; <strong style="color:#9b6fc9">morado</strong> para intuición espiritual; <strong style="color:#c9a84c">dorado</strong> para éxito y abundancia.</p><p style="margin-top:14px;">La vela se carga con intención mediante tacto y visualización. Puede inscribirse con símbolos rúnicos o sigilos. El humo que asciende lleva el deseo al universo, y la dirección de la llama puede usarse para adivinación.</p></div>
        </div>
        <div class="acc-item">
            <button class="acc-header" onclick="toggleAcc(this)">📖 El Grimorio — Libro de las Sombras <span class="acc-arrow">▾</span></button>
            <div class="acc-body"><p>El grimorio es el libro personal de una bruja: registro de hechizos, correspondencias, sueños, experiencias rituales, herbolaria y reflexiones espirituales. Los grimorios históricos más famosos son: <em>La Clavícula de Salomón</em> (s. XIV-XV), el <em>Grand Grimoire</em> (s. XVII), y <em>Le Petit Albert</em> (1722).</p><p style="margin-top:14px;">Gerald Gardner introdujo el término "Libro de las Sombras" en la Wicca en los años 50. En la tradición wiccana, el libro se copia a mano al iniciarse y se quema al morir la practicante para que su magia no caiga en manos equivocadas.</p></div>
        </div>
        <div class="acc-item">
            <button class="acc-header" onclick="toggleAcc(this)">🌕 Rituales Lunares <span class="acc-arrow">▾</span></button>
            <div class="acc-body"><p><strong style="color:rgba(230,215,200,.9)">Luna nueva:</strong> intenciones, comenzar proyectos nuevos, siembra mágica. <strong style="color:rgba(230,215,200,.9)">Luna creciente:</strong> acción, atracción de lo deseado. <strong style="color:rgba(230,215,200,.9)">Luna llena:</strong> culminación, poder máximo, adivinación, gratitud. <strong style="color:rgba(230,215,200,.9)">Luna menguante:</strong> liberar, cortar vínculos, limpiezas. <strong style="color:rgba(230,215,200,.9)">Luna oscura:</strong> introspección, magia de destierro, trabajo con la sombra.</p><p style="margin-top:14px;">La <em>esbat</em> es el nombre tradicional para las reuniones rituales en luna llena de un coven. Distinto del sabbat (festividades del año). La luna azul —segunda luna llena en un mes— se considera especialmente poderosa.</p></div>
        </div>
        <div class="acc-item">
            <button class="acc-header" onclick="toggleAcc(this)">🔮 Scrying y Adivinación <span class="acc-arrow">▾</span></button>
            <div class="acc-body"><p>El <em>scrying</em> es la práctica de mirar fijamente una superficie reflectante para recibir visiones. El espejo negro (<em>black mirror</em>), la bola de cristal, el agua oscura y el fuego son los métodos más comunes. John Dee, astrólogo de la Reina Isabel I, utilizó un espejo de obsidiana azteca que hoy se conserva en el Museo Británico de Londres.</p><p style="margin-top:14px;">Otras formas de adivinación: el tarot (documentado desde el s. XV en Italia), runas nórdicas, ogam celta, lectura de entrañas (<em>haruspicina</em>), vuelo de pájaros (<em>auspicia</em>), y la popular tasseomancia (lectura de posos de té).</p></div>
        </div>
        <div class="acc-item">
            <button class="acc-header" onclick="toggleAcc(this)">🧿 Sigilos y Escritura Mágica <span class="acc-arrow">▾</span></button>
            <div class="acc-body"><p>Un sigilo es un símbolo cargado con intención mágica. La forma moderna fue desarrollada por Austin Osman Spare (1886–1956): escribir una intención, eliminar letras repetidas y vocales, y reordenar los trazos en un símbolo abstracto. Alfabetos históricos: el Theban ("Alfabeto de las Brujas"), el Enochiano de John Dee, el Celestial y el Malachim.</p><p style="margin-top:14px;">En la Chaos Magick, el sigilo se "activa" haciendo que la mente consciente lo olvide para que el subconsciente trabaje en manifestar la intención. Técnicas de activación incluyen meditación, orgasmo (la técnica de Spare) o quema del símbolo.</p></div>
        </div>
        <div class="acc-item">
            <button class="acc-header" onclick="toggleAcc(this)">🪆 Poppets — Imagen Mágica <span class="acc-arrow">▾</span></button>
            <div class="acc-body"><p>El vudú popular de los muñecos es el ritual más malinterpretado. En la tradición original, los <em>poppets</em> se usaban principalmente para curación: la figura representaba al paciente y se trabajaba sobre ella para promover la sanación.</p><p style="margin-top:14px;">Evidencia arqueológica muestra muñecos rituales en el Antiguo Egipto, Grecia y Roma (donde se llamaban <em>kolossoi</em>). Los encontrados en juicios medievales ingleses eran generalmente con propósito de curación o como evidencia plantada por los acusadores.</p></div>
        </div>
        <div class="acc-item">
            <button class="acc-header" onclick="toggleAcc(this)">🧪 Pociones y Ungüentos <span class="acc-arrow">▾</span></button>
            <div class="acc-body"><p>El "ungüento volador" (<em>flying ointment</em>) es una de las tradiciones más documentadas. Las investigaciones históricas y farmacológicas modernas confirman que las recetas medievales —belladona, mandrágora, beleño y acónito en grasa animal— producen estados de trance intensos y sensaciones de vuelo cuando se aplican sobre la piel.</p><p style="margin-top:14px;">Las pociones de amor (<em>philtra</em>) eran tan comunes en Roma que Julio César legalizó ciertos ingredientes. Las de memoria y sabiduría —miel, agua de lluvia, polen— tienen paralelos en la apicultura sagrada de culturas desde Anatolia hasta Irlanda.</p></div>
        </div>
        <div class="acc-item">
            <button class="acc-header" onclick="toggleAcc(this)">🌀 Trabajo con la Sombra <span class="acc-arrow">▾</span></button>
            <div class="acc-body"><p>Práctica moderna de introspección psicológica con raíces en la psicología jungiana. La "sombra" es el conjunto de aspectos inconscientes y reprimidos de la personalidad. En brujería contemporánea, el trabajo con la sombra implica rituales en luna oscura o Samhain para confrontar los propios miedos, heridas y patrones inconscientes.</p><p style="margin-top:14px;">No es lo mismo que la "magia oscura": su propósito es la integración y la sanación, no el daño. Muchas brujas la consideran la práctica más avanzada y transformadora de la brujería moderna.</p></div>
        </div>
    </div>
</section>

<!-- ══════════════════════════════════════════════ BESTIARIO -->
<section id="bestiario">
    <span class="section-eyebrow">Compañeros y criaturas</span>
    <h2 class="section-title">Bestiario de la Brujería</h2>
    <p class="section-intro">Cada tradición tiene sus criaturas mágicas. Aliadas, familiares, guardianas y adversarias que pueblan el imaginario de las brujas del mundo.</p>
    <div class="ornament">— ✦ —</div>

    <div class="bestiary">
        <div class="beast-card">
            <span class="beast-icon">🐈‍⬛</span>
            <div class="beast-name">El Familiar</div>
            <span class="beast-origin">Europa · Siglos XV–XVIII</span>
            <p class="beast-desc">Un espíritu en forma de animal que asistía a la bruja: gatos, sapos, liebres, perros negros. En los juicios de Essex las acusadas describían a sus familiares con nombres propios y afecto profundo. La teología cristiana los convirtió en demonios menores.</p>
        </div>
        <div class="beast-card">
            <span class="beast-icon">🐦‍⬛</span>
            <div class="beast-name">El Cuervo</div>
            <span class="beast-origin">Universal</span>
            <p class="beast-desc">Mensajero entre mundos. Odín poseía dos cuervos: Huginn (pensamiento) y Muninn (memoria). En la mitología celta, la diosa Morrigán adoptaba su forma. Su inteligencia extraordinaria y apariencia oscura los vinculó a lo misterioso en casi todas las culturas.</p>
        </div>
        <div class="beast-card">
            <span class="beast-icon">🦉</span>
            <div class="beast-name">La Lechuza</div>
            <span class="beast-origin">América · Europa · Asia</span>
            <p class="beast-desc">Símbolo de Atenea y la sabiduría en Grecia; presagio de muerte en Mesoamérica; bruja transformada en México. El <em>tecolote</em> azteca era mensajero de Mictlantecuhtli, dios de la muerte.</p>
        </div>
        <div class="beast-card">
            <span class="beast-icon">🐍</span>
            <div class="beast-name">La Serpiente</div>
            <span class="beast-origin">Universal</span>
            <p class="beast-desc">Símbolo de renovación (la muda de piel), conocimiento prohibido y el inframundo. Medusa, Circe, Lilith: las grandes brujas míticas se rodean de serpientes. El báculo de Asclepio con su serpiente persiste en el símbolo médico actual.</p>
        </div>
        <div class="beast-card">
            <span class="beast-icon">🐸</span>
            <div class="beast-name">El Sapo</div>
            <span class="beast-origin">Europa Occidental</span>
            <p class="beast-desc">El familiar más popular en los juicios ingleses. En Alemania era animal de Holda, diosa del invierno. Sus secreciones glandulares contienen bufotoxinas con efectos psicoactivos documentados.</p>
        </div>
        <div class="beast-card">
            <span class="beast-icon">🐺</span>
            <div class="beast-name">El Hombre Lobo</div>
            <span class="beast-origin">Europa</span>
            <p class="beast-desc">Asociado a la brujería en los juicios del s. XVI. Se creía que brujos podían transformarse mediante ungüentos. En Livonia (1692) se procesaron hombres que afirmaban ser hombres lobo que combatían a brujas malignas en el inframundo para proteger las cosechas.</p>
        </div>
        <div class="beast-card">
            <span class="beast-icon">🦇</span>
            <div class="beast-name">El Murciélago</div>
            <span class="beast-origin">Europa · Mesoamérica</span>
            <p class="beast-desc">Criatura del crepúsculo. Para los mayas, Camazotz era el dios murciélago del inframundo Xibalbá. En la iconografía medieval el diablo portaba alas de murciélago, en oposición a los ángeles con alas de ave.</p>
        </div>
        <div class="beast-card">
            <span class="beast-icon">🕷️</span>
            <div class="beast-name">La Araña</div>
            <span class="beast-origin">Universal</span>
            <p class="beast-desc">Tejedora del destino. Aracne desafió a Atenea. Las Parcas tejiendo el hilo de la vida. Anansi en África Occidental. La araña como símbolo de la bruja que teje hechizos apareció con fuerza en la literatura romántica del s. XIX.</p>
        </div>
    </div>
</section>

<!-- ══════════════════════════════════════════════ SUBCULTURAS -->
<section id="subculturas">
    <span class="section-eyebrow">El renacimiento</span>
    <h2 class="section-title">La Bruja del Siglo XXI</h2>
    <p class="section-intro">La brujería contemporánea es un fenómeno cultural en auge. La crisis de instituciones tradicionales y la búsqueda de espiritualidad alternativa ha traído millones de personas al mundo de lo oculto.</p>
    <div class="ornament">— ✦ —</div>

    <div class="cards">
        <div class="card">
            <span class="card-icon">🌿</span>
            <h3>Green Witch</h3>
            <p>Su altar es el jardín. Trabaja con plantas medicinales, espíritus de la naturaleza y los ciclos de las estaciones. Hereda directamente la tradición de las curanderas medievales. Se conecta a través de la herboristería, el compostaje y los paseos en bosque.</p>
            <span class="card-tag">Earth Magic</span>
        </div>
        <div class="card">
            <span class="card-icon">🌑</span>
            <h3>Gothic Witch</h3>
            <p>Fusión de espiritualidad oscura y estética gótica. Trabaja con la muerte, los ancestros y la luna oscura. Se nutre del Romanticismo victoriano, la literatura de terror y la tradición ctónica griega.</p>
            <span class="card-tag">Dark Aesthetics</span>
        </div>
        <div class="card">
            <span class="card-icon">⭐</span>
            <h3>Cosmic Witch</h3>
            <p>Trabaja con la astrología, el tarot y las energías planetarias. Cada hechizo se programa según la posición de los planetas. Combina la astronomía moderna con la astrología helenística y babilónica.</p>
            <span class="card-tag">Astrology</span>
        </div>
        <div class="card">
            <span class="card-icon">🏡</span>
            <h3>Cottage Witch</h3>
            <p>Magia del hogar y la cocina. Cocina ritual, pan bendecido, hierbas colgadas en las vigas. Su espacio sagrado es la cocina. Integra lo sagrado en lo cotidiano: cada receta puede ser un hechizo.</p>
            <span class="card-tag">Hearth Magic</span>
        </div>
        <div class="card">
            <span class="card-icon">🌊</span>
            <h3>Sea Witch</h3>
            <p>Conectada al mar, las mareas y la luna. Usa conchas, sal marina, algas y arena en sus rituales. Común en culturas costeras de todo el mundo. La tradición noruega de las <em>skerry witches</em> o brujas de los arrecifes.</p>
            <span class="card-tag">Water Magic</span>
        </div>
        <div class="card">
            <span class="card-icon">📚</span>
            <h3>Eclectic Witch</h3>
            <p>Toma lo que resuena de múltiples tradiciones: algo de Wicca, algo de brujería tradicional, algo de budismo, algo de tradición indígena. Filosofía personal sobre dogma. La corriente más numerosa en la actualidad.</p>
            <span class="card-tag">Syncretic</span>
        </div>
        <div class="card">
            <span class="card-icon">🎭</span>
            <h3>WitchTok</h3>
            <p>Un fenómeno del siglo XXI. Millones de jóvenes aprendiendo sobre cristales, tarot y hechizos a través de redes sociales. El hashtag #WitchTok supera los 40 mil millones de vistas en TikTok, generando debates sobre apropiación cultural y autenticidad.</p>
            <span class="card-tag">Digital Age</span>
        </div>
        <div class="card">
            <span class="card-icon">✊</span>
            <h3>Brujería Política</h3>
            <p>Desde los años 60, la figura de la bruja ha sido reapropiada por el feminismo. El grupo WITCH (1968) lanzó hexes contra Wall Street. Hoy, lanzar hechizos contra políticos es un acto de protesta regular y simbólico.</p>
            <span class="card-tag">Feminist</span>
        </div>
    </div>
</section>

<!-- ══════════════════════════════════════════════ FOLKLORE -->
<section id="folklore">
    <span class="section-eyebrow">Mitos y leyendas</span>
    <h2 class="section-title">Folklore y Leyendas</h2>
    <p class="section-intro">Cada rincón del mundo ha desarrollado sus propias figuras de bruja, reflejo de sus miedos, valores y paisajes naturales.</p>
    <div class="ornament">— ✦ —</div>

    <div class="cards" style="margin-bottom:60px;">
        <div class="card">
            <span class="card-icon">🏚️</span>
            <h3>Baba Yaga</h3>
            <p>La bruja más fascinante del folclore eslavo. Vive en una cabaña con patas de gallina que gira sobre sí misma. Viaja en un mortero. Puede ser guía, adversaria o aliada dependiendo del comportamiento del visitante: premia la iniciativa y castiga la pereza.</p>
        </div>
        <div class="card">
            <span class="card-icon">🧿</span>
            <h3>La Strega Italiana</h3>
            <p>En la <em>stregheria</em> italiana, las <em>streghe</em> seguían a Diana y su hermano Lucifer (la estrella de la mañana, no el diablo cristiano). Charles Leland documentó estas tradiciones en <em>Aradia, el Evangelio de las Brujas</em> (1899).</p>
        </div>
        <div class="card">
            <span class="card-icon">🌙</span>
            <h3>La Bruja de Chiloé</h3>
            <p>En el archipiélago de Chiloé (Chile) existe la mitología de brujería más elaborada de América del Sur. La <em>Recta Provincia</em> es la sociedad secreta de brujos. El <em>Imbunche</em> es su guardián: un niño transformado que custodia sus secretos.</p>
        </div>
        <div class="card">
            <span class="card-icon">🪄</span>
            <h3>Circe y Medea</h3>
            <p>Las dos grandes brujas de la mitología griega. Circe transformó a los hombres de Ulises en cerdos. Medea ayudó a Jasón con su conocimiento de hierbas. Prototipos de la "bruja traicionada": mujeres poderosas destruidas por el amor.</p>
        </div>
        <div class="card">
            <span class="card-icon">🌿</span>
            <h3>La Curandera Latinoamericana</h3>
            <p>La <em>curandera</em> es la figura equivalente en América Latina: sanadora, intermediaria con los espíritus, experta en plantas y ritual. Trabaja con el <em>mal de ojo</em>, el <em>susto</em> y la <em>envidia</em> como categorías de enfermedad.</p>
        </div>
        <div class="card">
            <span class="card-icon">🔥</span>
            <h3>La Llorona</h3>
            <p>La figura fantasmal latinoamericana más conocida. Una mujer que ahogó a sus hijos y penó en la oscuridad. Tiene paralelos en la Lamia griega, la Lilith hebrea y la Banshee irlandesa. Todas: mujeres poderosas y aterradoras, castigadas por transgredir el orden.</p>
        </div>
    </div>

    <div class="split">
        <div class="split-img">
            <div class="split-img-frame"></div>
            <img src="https://blog.artsper.com/wp-content/uploads/2025/04/Francisco_Goya_-_Witches_Sabbath_1789_detail.jpg" alt="Aquelarre - Francisco de Goya, 1789">
        </div>
        <div class="split-text">
            <h2>El Aquelarre</h2>
            <p class="lead">La reunión nocturna de brujas es quizás la imagen más persistente y más fabricada de toda la historia de la brujería.</p>
            <p>La palabra <em>aquelarre</em> viene del vasco <em>aker larre</em>: "prado del macho cabrío". Los inquisidores describían reuniones presididas por el diablo en forma de macho cabrío, donde las brujas danzaban y renegaban de Cristo.</p>
            <p>Los historiadores modernos coinciden: la imagen del aquelarre fue casi enteramente una construcción de los inquisidores. Las confesiones obtenidas bajo tortura coincidían porque los torturadores sugerían los detalles.</p>
        </div>
    </div>
</section>

<!-- ══════════════════════════════════════════════ SIMBOLOS -->
<section id="simbolos">
    <span class="section-eyebrow">Lenguaje oculto</span>
    <h2 class="section-title">Símbolos y Herramientas</h2>
    <p class="section-intro">La magia opera a través del simbolismo. Cada herramienta, cada figura geométrica, cada número tiene una correspondencia en el universo de la brujería.</p>
    <div class="ornament">— ✦ —</div>

    <div class="concept-list">
        <div class="concept-item">
            <div class="concept-num">⛤</div>
            <div class="concept-text">
                <h4>El Pentagrama</h4>
                <p>La estrella de cinco puntas dentro de un círculo. Los cinco puntos representan los cuatro elementos más el espíritu. Con una punta hacia arriba es símbolo de luz y protección. Fue símbolo cristiano antes de convertirse en "diabólico" en el siglo XIX. Los pitagóricos lo usaban como contraseña secreta.</p>
            </div>
        </div>
        <div class="concept-item">
            <div class="concept-num">☽</div>
            <div class="concept-text">
                <h4>La Triple Luna</h4>
                <p>Luna creciente, luna llena y luna menguante. Representa a la Diosa en sus tres aspectos: Doncella (creciente), Madre (llena) y Anciana o Crone (menguante). El arquetipo de la bruja en su forma más auténtica y poderosa. La "Crone" fue deliberadamente desacralizada por el patriarcado medieval.</p>
            </div>
        </div>
        <div class="concept-item">
            <div class="concept-num">🌀</div>
            <div class="concept-text">
                <h4>El Trisquel y la Espiral</h4>
                <p>La espiral triple es uno de los símbolos más antiguos, grabado en Newgrange (Irlanda) hace 5.200 años. Representa los tres mundos: el celestial, el terreno y el inframundo. También los tres aspectos del tiempo: pasado, presente y futuro.</p>
            </div>
        </div>
        <div class="concept-item">
            <div class="concept-num">🗡️</div>
            <div class="concept-text">
                <h4>El Athame</h4>
                <p>El cuchillo ritual de doble filo. No se usa para cortar físicamente, sino para dirigir energía, trazar el círculo mágico y cortar vínculos energéticos. Su contraparte femenina es el cáliz. La unión del athame en el cáliz en el ritual wicca representa la unión de los opuestos.</p>
            </div>
        </div>
        <div class="concept-item">
            <div class="concept-num">🧹</div>
            <div class="concept-text">
                <h4>La Escoba</h4>
                <p>La <em>besom</em> o escoba ritual no es para volar (eso fue solo folclore tardío). Sirve para barrer ritualmente el espacio antes de un ritual. Se coloca horizontalmente en la entrada de las casas para protección. Las escobas de boda en el folklore africano y afroamericano tienen función similar.</p>
            </div>
        </div>
        <div class="concept-item">
            <div class="concept-num">∞</div>
            <div class="concept-text">
                <h4>El Ouroboros</h4>
                <p>La serpiente que se muerde la cola: eternidad y ciclos perpetuos. Hallado en tumbas egipcias del siglo XIV a.C. En alquimia representa la unión de opuestos. En la brujería moderna, el ciclo eterno de la naturaleza y la magia.</p>
            </div>
        </div>
        <div class="concept-item">
            <div class="concept-num">🕯</div>
            <div class="concept-text">
                <h4>Los Cuatro Elementos</h4>
                <p>Fuego, Agua, Tierra y Aire son la base del sistema mágico occidental. Cada elemento tiene una dirección, una herramienta, una estación y un tipo de entidad espiritual (salamandras, ondinas, gnomos y sílfides). El sistema tiene raíces en la filosofía de Empédocles (s. V a.C.).</p>
            </div>
        </div>
        <div class="concept-item">
            <div class="concept-num">✦</div>
            <div class="concept-text">
                <h4>El Hexagrama</h4>
                <p>La estrella de seis puntas aparece en múltiples tradiciones. En la Cábala judía representa la unión de lo divino masculino y femenino. En la tradición hermética: "como arriba, así abajo". En magia ceremonial se usa para invocar fuerzas planetarias, cada punta vinculada a un planeta clásico.</p>
            </div>
        </div>
    </div>
</section>

<!-- ══════════════════════════════════════════════ FOOTER -->
<footer>
    <span class="footer-sigil">☽ ✦ ☾</span>
    <div class="footer-brand">Las Brujas</div>
    <div class="footer-divider"></div>
    <ul class="footer-links">
        <li><a href="#inicio">Inicio</a></li>
        <li><a href="#historia">Historia</a></li>
        <li><a href="#diosas">Diosas</a></li>
        <li><a href="#cazas">La Caza</a></li>
        <li><a href="#tradiciones">Tradiciones</a></li>
        <li><a href="#sabbats">Sabbats</a></li>
        <li><a href="#herbolaria">Herbolaria</a></li>
        <li><a href="#rituales">Rituales</a></li>
        <li><a href="#bestiario">Bestiario</a></li>
        <li><a href="#subculturas">Hoy</a></li>
        <li><a href="#folklore">Folklore</a></li>
        <li><a href="#simbolos">Símbolos</a></li>
    </ul>
    <p class="footer-copy">Sitio de carácter cultural e histórico. La información aquí presentada tiene fines educativos y de divulgación histórica.</p>
    <p style="margin-top:18px; font-family:'Cinzel',serif; font-size:.68rem; letter-spacing:.25em; color:rgba(201,168,76,.45); text-transform:uppercase;">✦ Creado por Mery C.E ✦</p>
</footer>

<script>
/* ── PARTICLES ── */
(function() {
    const canvas = document.getElementById('particles');
    const ctx = canvas.getContext('2d');
    let W, H, particles = [];
    function resize() { W = canvas.width = window.innerWidth; H = canvas.height = window.innerHeight; }
    window.addEventListener('resize', resize);
    resize();
    function rand(a, b) { return a + Math.random() * (b - a); }
    class Particle {
        constructor() { this.reset(); }
        reset() {
            this.x = rand(0, W); this.y = rand(H * .2, H);
            this.r = rand(.3, 1.8); this.vx = rand(-.1, .1); this.vy = rand(-.18, -.04);
            this.alpha = rand(.08, .5); this.da = rand(.0004, .0018) * (Math.random() > .5 ? 1 : -1);
        }
        update() {
            this.x += this.vx; this.y += this.vy; this.alpha += this.da;
            if (this.alpha < .04 || this.alpha > .55) this.da *= -1;
            if (this.y < -10 || this.x < -10 || this.x > W + 10) this.reset();
        }
        draw() {
            ctx.beginPath(); ctx.arc(this.x, this.y, this.r, 0, Math.PI*2);
            ctx.fillStyle = `rgba(201,168,76,${this.alpha})`; ctx.fill();
        }
    }
    for (let i = 0; i < 140; i++) particles.push(new Particle());
    function loop() {
        ctx.clearRect(0, 0, W, H);
        particles.forEach(p => { p.update(); p.draw(); });
        requestAnimationFrame(loop);
    }
    loop();
})();

/* ── ACCORDION ── */
function toggleAcc(btn) {
    const item = btn.parentElement;
    const isOpen = item.classList.contains('open');
    document.querySelectorAll('.acc-item').forEach(el => el.classList.remove('open'));
    if (!isOpen) item.classList.add('open');
}

/* ── SCROLL ANIMATIONS ── */
(function() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(e => {
            if (e.isIntersecting) {
                e.target.style.opacity = '1';
                e.target.style.transform = 'translateY(0)';
                // Progress bars
                e.target.querySelectorAll && e.target.querySelectorAll('.progress-item').forEach(pi => {
                    pi.classList.add('visible');
                });
                if (e.target.classList.contains('progress-item')) {
                    e.target.classList.add('visible');
                }
            }
        });
    }, { threshold: 0.08 });

    const targets = document.querySelectorAll('.card, .timeline-item, .herb-card, .beast-card, .concept-item, .quote-block, .split, .goddess-card, .tradition-card, .stat-box, .progress-item');
    targets.forEach((el, i) => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(26px)';
        el.style.transition = `opacity .65s ${i * 0.04}s ease, transform .65s ${i * 0.04}s ease`;
        observer.observe(el);
    });
})();

/* ── ACTIVE NAV LINK ── */
(function() {
    const sections = document.querySelectorAll('section[id]');
    const navLinks = document.querySelectorAll('nav a');
    window.addEventListener('scroll', () => {
        let current = '';
        sections.forEach(s => {
            if (window.scrollY >= s.offsetTop - 200) current = s.id;
        });
        navLinks.forEach(a => {
            a.style.color = a.getAttribute('href') === '#' + current
                ? 'rgba(201,168,76,.95)' : '';
        });
    });
})();
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)