#!/usr/bin/env python3
"""
Generador de Catálogo PDF - Espejos Laura
Crea un catálogo profesional de alta calidad con renders SVG realistas
de espejos LED para presentación a clientes.
"""

from weasyprint import HTML
import os

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

# ============================================================
# ESTILOS CSS
# ============================================================
CSS = """
@page {
  size: A4;
  margin: 0;
}
@font-face {
  font-family: 'Elegant';
  src: local('Georgia');
}
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
  color: #1a1a1a;
  background: #000;
}
.page {
  width: 210mm;
  height: 297mm;
  page-break-after: always;
  position: relative;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background: linear-gradient(180deg, #0a0a0a 0%, #1a1a2e 50%, #0a0a0a 100%);
}
.page:last-child {
  page-break-after: avoid;
}

/* PORTADA */
.cover {
  text-align: center;
  background: linear-gradient(180deg, #000000 0%, #0d0d1a 30%, #1a1a2e 60%, #0d0d1a 90%, #000000 100%);
}
.cover-logo {
  width: 180px;
  height: 180px;
  margin: 0 auto 30px;
  border-radius: 50%;
  border: 3px solid #c9a96e;
  display: flex;
  align-items: center;
  justify-content: center;
  background: radial-gradient(circle, #1a1a2e 0%, #000 70%);
  box-shadow: 0 0 60px rgba(201, 169, 110, 0.3), 0 0 120px rgba(201, 169, 110, 0.1);
}
.cover h1 {
  font-family: Georgia, serif;
  font-size: 52px;
  font-weight: 300;
  letter-spacing: 12px;
  text-transform: uppercase;
  color: #c9a96e;
  text-shadow: 0 0 30px rgba(201, 169, 110, 0.5);
  margin-bottom: 10px;
}
.cover h2 {
  font-size: 18px;
  font-weight: 300;
  letter-spacing: 8px;
  text-transform: uppercase;
  color: #888;
  margin-bottom: 60px;
}
.cover-line {
  width: 200px;
  height: 1px;
  background: linear-gradient(90deg, transparent, #c9a96e, transparent);
  margin: 30px auto;
}
.cover-subtitle {
  font-size: 14px;
  color: #666;
  letter-spacing: 4px;
  text-transform: uppercase;
}
.cover-contact {
  position: absolute;
  bottom: 40px;
  text-align: center;
  width: 100%;
  color: #888;
  font-size: 13px;
  letter-spacing: 2px;
}

/* PÁGINAS DE PRODUCTO */
.product-page {
  padding: 30px 40px;
  background: linear-gradient(180deg, #0a0a0a 0%, #111122 50%, #0a0a0a 100%);
}
.product-header {
  text-align: center;
  margin-bottom: 20px;
}
.product-art {
  font-size: 11px;
  letter-spacing: 4px;
  color: #c9a96e;
  text-transform: uppercase;
  margin-bottom: 5px;
}
.product-title {
  font-family: Georgia, serif;
  font-size: 28px;
  font-weight: 300;
  color: #fff;
  letter-spacing: 3px;
}
.product-render {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 20px 0;
}
.product-specs {
  text-align: center;
  padding: 20px;
  border-top: 1px solid rgba(201, 169, 110, 0.3);
}
.spec-label {
  font-size: 11px;
  letter-spacing: 3px;
  color: #888;
  text-transform: uppercase;
  margin-bottom: 5px;
}
.spec-value {
  font-size: 22px;
  color: #fff;
  font-weight: 300;
  letter-spacing: 2px;
}
.product-features {
  display: flex;
  justify-content: center;
  gap: 40px;
  margin-top: 15px;
}
.feature {
  text-align: center;
}
.feature-icon {
  font-size: 20px;
  margin-bottom: 5px;
  color: #c9a96e;
}
.feature-text {
  font-size: 10px;
  color: #888;
  letter-spacing: 2px;
  text-transform: uppercase;
}
.page-footer {
  position: absolute;
  bottom: 20px;
  width: 100%;
  text-align: center;
  font-size: 9px;
  color: #555;
  letter-spacing: 2px;
}
.sizes-container {
  display: flex;
  gap: 30px;
  justify-content: center;
  align-items: flex-end;
  margin-top: 10px;
}
.size-option {
  text-align: center;
}
.size-label {
  font-size: 16px;
  color: #c9a96e;
  margin-top: 8px;
  letter-spacing: 1px;
}
"""


# ============================================================
# SVG RENDERS - Renders realistas de cada espejo LED
# ============================================================

def svg_cover_mirror():
    """Logo SVG para la portada - espejo elegante"""
    return '''
    <svg width="120" height="120" viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <radialGradient id="mirror-grad" cx="50%" cy="40%" r="50%">
          <stop offset="0%" stop-color="#4a6fa5"/>
          <stop offset="60%" stop-color="#2a3f5f"/>
          <stop offset="100%" stop-color="#1a1a2e"/>
        </radialGradient>
        <filter id="glow">
          <feGaussianBlur stdDeviation="3" result="blur"/>
          <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
          </feMerge>
        </filter>
      </defs>
      <circle cx="60" cy="60" r="50" fill="url(#mirror-grad)" stroke="#c9a96e" stroke-width="2"/>
      <ellipse cx="60" cy="50" rx="25" ry="30" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="1"/>
      <circle cx="60" cy="60" r="52" fill="none" stroke="#c9a96e" stroke-width="0.5" opacity="0.5" filter="url(#glow)"/>
    </svg>
    '''


def svg_modelo_2():
    """Espejo rectangular LED 80x58cm - luz perimetral"""
    return '''
    <svg width="380" height="280" viewBox="0 0 380 280" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="m2-wall" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stop-color="#2a2a3a"/>
          <stop offset="100%" stop-color="#1a1a28"/>
        </linearGradient>
        <radialGradient id="m2-mirror" cx="50%" cy="40%" r="60%">
          <stop offset="0%" stop-color="#3a4a6a"/>
          <stop offset="40%" stop-color="#2a3a55"/>
          <stop offset="100%" stop-color="#1a2040"/>
        </radialGradient>
        <filter id="m2-led-glow">
          <feGaussianBlur stdDeviation="8" result="blur"/>
          <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
          </feMerge>
        </filter>
        <filter id="m2-soft-glow">
          <feGaussianBlur stdDeviation="15"/>
        </filter>
        <linearGradient id="m2-led-top" x1="0%" y1="100%" x2="0%" y2="0%">
          <stop offset="0%" stop-color="#ffffff"/>
          <stop offset="100%" stop-color="#e0e8ff"/>
        </linearGradient>
      </defs>
      <!-- Pared de fondo -->
      <rect width="380" height="280" fill="url(#m2-wall)"/>
      <!-- Resplandor LED en la pared -->
      <rect x="40" y="30" width="300" height="220" rx="5" fill="none" 
            stroke="rgba(200,220,255,0.15)" stroke-width="40" filter="url(#m2-soft-glow)"/>
      <!-- Espejo principal -->
      <rect x="60" y="50" width="260" height="180" rx="3" fill="url(#m2-mirror)"
            stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
      <!-- Reflejo sutil en el espejo -->
      <ellipse cx="150" cy="110" rx="60" ry="40" fill="rgba(255,255,255,0.03)"/>
      <!-- LED perimetral -->
      <rect x="58" y="48" width="264" height="184" rx="4" fill="none"
            stroke="url(#m2-led-top)" stroke-width="2.5" filter="url(#m2-led-glow)" opacity="0.9"/>
      <!-- Línea LED interior decorativa -->
      <rect x="75" y="65" width="230" height="150" rx="2" fill="none"
            stroke="rgba(200,220,255,0.3)" stroke-width="0.5"/>
      <!-- Puntos de luz en las esquinas -->
      <circle cx="60" cy="50" r="3" fill="#fff" opacity="0.8" filter="url(#m2-led-glow)"/>
      <circle cx="320" cy="50" r="3" fill="#fff" opacity="0.8" filter="url(#m2-led-glow)"/>
      <circle cx="60" cy="230" r="3" fill="#fff" opacity="0.8" filter="url(#m2-led-glow)"/>
      <circle cx="320" cy="230" r="3" fill="#fff" opacity="0.8" filter="url(#m2-led-glow)"/>
    </svg>
    '''


def svg_modelo_3():
    """Espejo circular con grecas rojas LED"""
    return '''
    <svg width="300" height="300" viewBox="0 0 300 300" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <radialGradient id="m3-mirror" cx="50%" cy="40%" r="50%">
          <stop offset="0%" stop-color="#3a4a6a"/>
          <stop offset="50%" stop-color="#2a3a55"/>
          <stop offset="100%" stop-color="#1a2040"/>
        </radialGradient>
        <filter id="m3-glow">
          <feGaussianBlur stdDeviation="6" result="blur"/>
          <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
          </feMerge>
        </filter>
        <filter id="m3-wall-glow">
          <feGaussianBlur stdDeviation="20"/>
        </filter>
      </defs>
      <!-- Pared -->
      <rect width="300" height="300" fill="#1a1a28"/>
      <!-- Resplandor en pared -->
      <circle cx="150" cy="150" r="130" fill="rgba(200,100,100,0.08)" filter="url(#m3-wall-glow)"/>
      <!-- Marco exterior con grecas -->
      <circle cx="150" cy="150" r="125" fill="none" stroke="#8b2020" stroke-width="18" opacity="0.9"/>
      <!-- Patrón de grecas -->
      <circle cx="150" cy="150" r="125" fill="none" stroke="#c43030" stroke-width="2" 
              stroke-dasharray="15 8" filter="url(#m3-glow)"/>
      <circle cx="150" cy="150" r="118" fill="none" stroke="#c43030" stroke-width="1" 
              stroke-dasharray="8 12" opacity="0.7"/>
      <circle cx="150" cy="150" r="132" fill="none" stroke="#c43030" stroke-width="1" 
              stroke-dasharray="8 12" opacity="0.7"/>
      <!-- Espejo -->
      <circle cx="150" cy="150" r="108" fill="url(#m3-mirror)"/>
      <!-- Reflejo -->
      <ellipse cx="130" cy="130" rx="40" ry="50" fill="rgba(255,255,255,0.04)"/>
      <!-- LED interno -->
      <circle cx="150" cy="150" r="108" fill="none" stroke="rgba(255,200,200,0.4)" 
              stroke-width="1.5" filter="url(#m3-glow)"/>
    </svg>
    '''


def svg_modelo_4():
    """Espejo circular con marco dorado concéntrico"""
    return '''
    <svg width="300" height="300" viewBox="0 0 300 300" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <radialGradient id="m4-mirror" cx="50%" cy="40%" r="50%">
          <stop offset="0%" stop-color="#3a4a6a"/>
          <stop offset="50%" stop-color="#2a3a55"/>
          <stop offset="100%" stop-color="#1a2040"/>
        </radialGradient>
        <linearGradient id="m4-gold" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#d4a847"/>
          <stop offset="50%" stop-color="#c9a96e"/>
          <stop offset="100%" stop-color="#b8860b"/>
        </linearGradient>
        <filter id="m4-glow">
          <feGaussianBlur stdDeviation="5" result="blur"/>
          <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
          </feMerge>
        </filter>
        <filter id="m4-wall-glow">
          <feGaussianBlur stdDeviation="20"/>
        </filter>
      </defs>
      <rect width="300" height="300" fill="#1a1a28"/>
      <!-- Resplandor dorado en pared -->
      <circle cx="150" cy="150" r="135" fill="rgba(201,169,110,0.06)" filter="url(#m4-wall-glow)"/>
      <!-- Marco dorado exterior -->
      <circle cx="150" cy="150" r="130" fill="none" stroke="url(#m4-gold)" stroke-width="3" opacity="0.9"/>
      <circle cx="150" cy="150" r="125" fill="none" stroke="url(#m4-gold)" stroke-width="8" opacity="0.6"/>
      <circle cx="150" cy="150" r="118" fill="none" stroke="url(#m4-gold)" stroke-width="2" opacity="0.8"/>
      <!-- LED dorado -->
      <circle cx="150" cy="150" r="125" fill="none" stroke="#c9a96e" stroke-width="1" 
              filter="url(#m4-glow)" opacity="0.8"/>
      <!-- Espejo -->
      <circle cx="150" cy="150" r="112" fill="url(#m4-mirror)"/>
      <!-- Reflejo -->
      <ellipse cx="130" cy="125" rx="35" ry="45" fill="rgba(255,255,255,0.04)"/>
      <!-- Borde interno LED -->
      <circle cx="150" cy="150" r="112" fill="none" stroke="rgba(201,169,110,0.5)" 
              stroke-width="1" filter="url(#m4-glow)"/>
    </svg>
    '''



def svg_modelo_5():
    """Espejo circular LED simple con borde naranja iluminado"""
    return '''
    <svg width="300" height="300" viewBox="0 0 300 300" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <radialGradient id="m5-mirror" cx="50%" cy="40%" r="50%">
          <stop offset="0%" stop-color="#2a3a5a"/>
          <stop offset="50%" stop-color="#1a2a45"/>
          <stop offset="100%" stop-color="#101830"/>
        </radialGradient>
        <filter id="m5-glow">
          <feGaussianBlur stdDeviation="8" result="blur"/>
          <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
          </feMerge>
        </filter>
        <filter id="m5-wall-glow">
          <feGaussianBlur stdDeviation="25"/>
        </filter>
      </defs>
      <rect width="300" height="300" fill="#1a1a28"/>
      <!-- Resplandor intenso en pared -->
      <circle cx="150" cy="150" r="140" fill="rgba(255,180,100,0.08)" filter="url(#m5-wall-glow)"/>
      <!-- Espejo -->
      <circle cx="150" cy="150" r="120" fill="url(#m5-mirror)"/>
      <!-- Reflejo -->
      <ellipse cx="130" cy="120" rx="40" ry="50" fill="rgba(255,255,255,0.03)"/>
      <!-- LED perimetral blanco/naranja -->
      <circle cx="150" cy="150" r="122" fill="none" stroke="#ff9933" stroke-width="3" 
              filter="url(#m5-glow)" opacity="0.9"/>
      <circle cx="150" cy="150" r="124" fill="none" stroke="rgba(255,255,255,0.8)" 
              stroke-width="1" filter="url(#m5-glow)"/>
      <!-- Efecto de brillo puntual -->
      <circle cx="150" cy="28" r="4" fill="#fff" opacity="0.7" filter="url(#m5-glow)"/>
      <circle cx="272" cy="150" r="4" fill="#fff" opacity="0.5" filter="url(#m5-glow)"/>
    </svg>
    '''


def svg_modelo_6():
    """Espejo Hello Kitty con LED silueta"""
    return '''
    <svg width="340" height="300" viewBox="0 0 340 300" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <radialGradient id="m6-mirror" cx="50%" cy="45%" r="50%">
          <stop offset="0%" stop-color="#3a4a6a"/>
          <stop offset="50%" stop-color="#2a3a55"/>
          <stop offset="100%" stop-color="#1a2040"/>
        </radialGradient>
        <filter id="m6-glow">
          <feGaussianBlur stdDeviation="6" result="blur"/>
          <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
          </feMerge>
        </filter>
        <filter id="m6-wall-glow">
          <feGaussianBlur stdDeviation="18"/>
        </filter>
      </defs>
      <rect width="340" height="300" fill="#1a1a28"/>
      <!-- Resplandor rosado en pared -->
      <ellipse cx="170" cy="160" rx="150" ry="130" fill="rgba(255,150,200,0.06)" filter="url(#m6-wall-glow)"/>
      <!-- Forma Hello Kitty - cara -->
      <ellipse cx="170" cy="160" rx="120" ry="100" fill="url(#m6-mirror)"/>
      <!-- Orejas -->
      <ellipse cx="100" cy="80" rx="35" ry="40" fill="url(#m6-mirror)"/>
      <ellipse cx="240" cy="80" rx="35" ry="40" fill="url(#m6-mirror)"/>
      <!-- LED contorno cara -->
      <ellipse cx="170" cy="160" rx="122" ry="102" fill="none" stroke="rgba(255,200,230,0.8)" 
               stroke-width="2" filter="url(#m6-glow)"/>
      <!-- LED contorno orejas -->
      <ellipse cx="100" cy="80" rx="37" ry="42" fill="none" stroke="rgba(255,200,230,0.8)" 
               stroke-width="2" filter="url(#m6-glow)"/>
      <ellipse cx="240" cy="80" rx="37" ry="42" fill="none" stroke="rgba(255,200,230,0.8)" 
               stroke-width="2" filter="url(#m6-glow)"/>
      <!-- Moño LED -->
      <circle cx="270" cy="65" r="15" fill="none" stroke="rgba(255,100,150,0.9)" stroke-width="2" filter="url(#m6-glow)"/>
      <circle cx="290" cy="50" r="12" fill="none" stroke="rgba(255,100,150,0.9)" stroke-width="2" filter="url(#m6-glow)"/>
      <circle cx="280" cy="58" r="5" fill="rgba(255,100,150,0.6)"/>
      <!-- Detalles faciales sutiles en el reflejo -->
      <circle cx="140" cy="150" r="8" fill="rgba(255,255,255,0.05)"/>
      <circle cx="200" cy="150" r="8" fill="rgba(255,255,255,0.05)"/>
      <!-- Reflejo -->
      <ellipse cx="150" cy="130" rx="40" ry="30" fill="rgba(255,255,255,0.03)"/>
    </svg>
    '''


def svg_modelo_7():
    """Espejo circular con diseño de naturaleza/ramas oriental"""
    return '''
    <svg width="320" height="320" viewBox="0 0 320 320" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <radialGradient id="m7-mirror" cx="50%" cy="40%" r="50%">
          <stop offset="0%" stop-color="#2a3a5a"/>
          <stop offset="50%" stop-color="#1a2a45"/>
          <stop offset="100%" stop-color="#101830"/>
        </radialGradient>
        <linearGradient id="m7-gold" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#d4a847"/>
          <stop offset="50%" stop-color="#c9a96e"/>
          <stop offset="100%" stop-color="#b8860b"/>
        </linearGradient>
        <filter id="m7-glow">
          <feGaussianBlur stdDeviation="4" result="blur"/>
          <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
          </feMerge>
        </filter>
        <filter id="m7-wall-glow">
          <feGaussianBlur stdDeviation="20"/>
        </filter>
      </defs>
      <rect width="320" height="320" fill="#1a1a28"/>
      <!-- Resplandor dorado -->
      <circle cx="160" cy="160" r="145" fill="rgba(201,169,110,0.06)" filter="url(#m7-wall-glow)"/>
      <!-- Marco circular dorado -->
      <circle cx="160" cy="160" r="135" fill="none" stroke="url(#m7-gold)" stroke-width="4" filter="url(#m7-glow)"/>
      <!-- Espejo -->
      <circle cx="160" cy="160" r="130" fill="url(#m7-mirror)"/>
      <!-- Diseño de ramas/naturaleza iluminado -->
      <!-- Tronco principal -->
      <path d="M 100 280 Q 120 220 140 180 Q 155 150 160 120 Q 165 90 155 60" 
            fill="none" stroke="#c9a96e" stroke-width="3" filter="url(#m7-glow)" opacity="0.8"/>
      <!-- Ramas -->
      <path d="M 140 180 Q 170 170 200 175" fill="none" stroke="#c9a96e" stroke-width="2" opacity="0.7" filter="url(#m7-glow)"/>
      <path d="M 155 140 Q 180 130 210 135" fill="none" stroke="#c9a96e" stroke-width="1.5" opacity="0.6" filter="url(#m7-glow)"/>
      <path d="M 160 120 Q 185 105 200 100" fill="none" stroke="#c9a96e" stroke-width="1.5" opacity="0.6" filter="url(#m7-glow)"/>
      <!-- Hojas/flores -->
      <circle cx="200" cy="175" r="4" fill="#c9a96e" opacity="0.5"/>
      <circle cx="210" cy="135" r="3" fill="#c9a96e" opacity="0.4"/>
      <circle cx="200" cy="100" r="3" fill="#c9a96e" opacity="0.4"/>
      <circle cx="155" cy="60" r="4" fill="#c9a96e" opacity="0.5"/>
      <!-- Plantas base -->
      <path d="M 80 270 Q 90 250 85 240 Q 80 230 90 220" fill="none" stroke="#c9a96e" stroke-width="1" opacity="0.5"/>
      <path d="M 110 275 Q 115 260 110 250" fill="none" stroke="#c9a96e" stroke-width="1" opacity="0.4"/>
      <!-- Luna creciente LED -->
      <path d="M 80 60 A 80 80 0 0 1 80 260" fill="none" stroke="#c9a96e" stroke-width="2" 
            filter="url(#m7-glow)" opacity="0.6"/>
    </svg>
    '''



def svg_modelo_8():
    """Espejo rectangular grande con marco decorativo LED 60x150cm"""
    return '''
    <svg width="200" height="440" viewBox="0 0 200 440" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="m8-mirror" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stop-color="#3a4a6a"/>
          <stop offset="50%" stop-color="#2a3a55"/>
          <stop offset="100%" stop-color="#1a2040"/>
        </linearGradient>
        <linearGradient id="m8-gold" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#d4a847"/>
          <stop offset="50%" stop-color="#c9a96e"/>
          <stop offset="100%" stop-color="#b8860b"/>
        </linearGradient>
        <filter id="m8-glow">
          <feGaussianBlur stdDeviation="6" result="blur"/>
          <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
          </feMerge>
        </filter>
        <filter id="m8-wall-glow">
          <feGaussianBlur stdDeviation="15"/>
        </filter>
      </defs>
      <rect width="200" height="440" fill="#1a1a28"/>
      <!-- Resplandor en pared -->
      <rect x="15" y="20" width="170" height="400" rx="15" fill="rgba(201,169,110,0.05)" filter="url(#m8-wall-glow)"/>
      <!-- Marco exterior -->
      <rect x="25" y="30" width="150" height="380" rx="12" fill="none" stroke="url(#m8-gold)" stroke-width="3"/>
      <!-- Espejo -->
      <rect x="35" y="40" width="130" height="360" rx="8" fill="url(#m8-mirror)"/>
      <!-- Marco decorativo interior con esquinas ornamentales -->
      <rect x="45" y="50" width="110" height="340" rx="15" fill="none" 
            stroke="#c9a96e" stroke-width="1.5" filter="url(#m8-glow)" opacity="0.7"/>
      <!-- Esquinas decorativas -->
      <path d="M 50 60 Q 50 50 60 50" fill="none" stroke="#c9a96e" stroke-width="2" filter="url(#m8-glow)"/>
      <path d="M 150 60 Q 150 50 140 50" fill="none" stroke="#c9a96e" stroke-width="2" filter="url(#m8-glow)"/>
      <path d="M 50 380 Q 50 390 60 390" fill="none" stroke="#c9a96e" stroke-width="2" filter="url(#m8-glow)"/>
      <path d="M 150 380 Q 150 390 140 390" fill="none" stroke="#c9a96e" stroke-width="2" filter="url(#m8-glow)"/>
      <!-- LED perimetral -->
      <rect x="33" y="38" width="134" height="364" rx="9" fill="none" 
            stroke="rgba(201,169,110,0.6)" stroke-width="1.5" filter="url(#m8-glow)"/>
      <!-- Reflejo -->
      <ellipse cx="80" cy="150" rx="30" ry="60" fill="rgba(255,255,255,0.03)"/>
    </svg>
    '''


def svg_modelo_9():
    """Espejo de arco con segmentos decorativos 70x160cm"""
    return '''
    <svg width="220" height="440" viewBox="0 0 220 440" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="m9-mirror" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stop-color="#3a4a6a"/>
          <stop offset="50%" stop-color="#2a3a55"/>
          <stop offset="100%" stop-color="#1a2040"/>
        </linearGradient>
        <filter id="m9-glow">
          <feGaussianBlur stdDeviation="5" result="blur"/>
          <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
          </feMerge>
        </filter>
        <filter id="m9-wall-glow">
          <feGaussianBlur stdDeviation="18"/>
        </filter>
        <linearGradient id="m9-gold" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#d4a847"/>
          <stop offset="50%" stop-color="#c9a96e"/>
          <stop offset="100%" stop-color="#b8860b"/>
        </linearGradient>
      </defs>
      <rect width="220" height="440" fill="#1a1a28"/>
      <!-- Resplandor -->
      <path d="M 40 420 L 40 140 A 70 70 0 0 1 180 140 L 180 420 Z" 
            fill="rgba(201,169,110,0.04)" filter="url(#m9-wall-glow)"/>
      <!-- Forma de arco - espejo principal -->
      <path d="M 50 410 L 50 130 A 60 60 0 0 1 170 130 L 170 410 Z" 
            fill="url(#m9-mirror)"/>
      <!-- Marco con segmentos -->
      <path d="M 50 410 L 50 130 A 60 60 0 0 1 170 130 L 170 410 Z" 
            fill="none" stroke="url(#m9-gold)" stroke-width="3"/>
      <!-- Segmentos decorativos horizontales -->
      <line x1="50" y1="180" x2="170" y2="180" stroke="#c9a96e" stroke-width="1" opacity="0.5"/>
      <line x1="50" y1="220" x2="170" y2="220" stroke="#c9a96e" stroke-width="1" opacity="0.5"/>
      <line x1="50" y1="260" x2="170" y2="260" stroke="#c9a96e" stroke-width="1" opacity="0.5"/>
      <line x1="50" y1="300" x2="170" y2="300" stroke="#c9a96e" stroke-width="1" opacity="0.5"/>
      <line x1="50" y1="340" x2="170" y2="340" stroke="#c9a96e" stroke-width="1" opacity="0.5"/>
      <line x1="50" y1="380" x2="170" y2="380" stroke="#c9a96e" stroke-width="1" opacity="0.5"/>
      <!-- Arco superior segmentado -->
      <path d="M 55 130 A 55 55 0 0 1 165 130" fill="none" stroke="#c9a96e" 
            stroke-width="1" stroke-dasharray="12 6" opacity="0.6"/>
      <!-- LED perimetral -->
      <path d="M 48 412 L 48 130 A 62 62 0 0 1 172 130 L 172 412 Z" 
            fill="none" stroke="rgba(201,169,110,0.7)" stroke-width="2" filter="url(#m9-glow)"/>
      <!-- Reflejo -->
      <ellipse cx="95" cy="200" rx="25" ry="50" fill="rgba(255,255,255,0.03)"/>
    </svg>
    '''


def svg_modelo_10():
    """Espejo circular con diseño floral y silueta femenina"""
    return '''
    <svg width="320" height="320" viewBox="0 0 320 320" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <radialGradient id="m10-mirror" cx="50%" cy="40%" r="50%">
          <stop offset="0%" stop-color="#3a4a6a"/>
          <stop offset="50%" stop-color="#2a3a55"/>
          <stop offset="100%" stop-color="#1a2040"/>
        </radialGradient>
        <filter id="m10-glow">
          <feGaussianBlur stdDeviation="5" result="blur"/>
          <feMerge>
            <feMergeNode in="blur"/>
            <feMergeNode in="SourceGraphic"/>
          </feMerge>
        </filter>
        <filter id="m10-wall-glow">
          <feGaussianBlur stdDeviation="20"/>
        </filter>
      </defs>
      <rect width="320" height="320" fill="#1a1a28"/>
      <!-- Resplandor rosado -->
      <circle cx="160" cy="160" r="145" fill="rgba(200,100,150,0.06)" filter="url(#m10-wall-glow)"/>
      <!-- Espejo -->
      <circle cx="160" cy="160" r="130" fill="url(#m10-mirror)"/>
      <!-- Borde LED rosa -->
      <circle cx="160" cy="160" r="132" fill="none" stroke="rgba(200,80,130,0.7)" 
              stroke-width="2.5" filter="url(#m10-glow)"/>
      <!-- Silueta femenina -->
      <path d="M 120 200 Q 115 180 118 165 Q 120 155 125 148 Q 130 140 135 135 
               Q 140 128 138 120 Q 136 112 140 105 Q 145 98 150 95 Q 155 92 160 95 
               Q 165 98 165 105 Q 165 112 162 118 Q 160 125 158 130" 
            fill="none" stroke="rgba(200,80,130,0.8)" stroke-width="2" filter="url(#m10-glow)"/>
      <!-- Cabello fluyendo -->
      <path d="M 150 95 Q 140 85 135 75 Q 132 68 138 62 Q 145 58 150 63 Q 155 68 152 78" 
            fill="none" stroke="rgba(200,80,130,0.6)" stroke-width="1.5" filter="url(#m10-glow)"/>
      <!-- Flores y ramas decorativas -->
      <path d="M 120 200 Q 100 190 85 175 Q 75 165 70 150 Q 68 140 72 130 Q 78 120 85 115 
               Q 92 110 100 108" 
            fill="none" stroke="rgba(200,80,130,0.7)" stroke-width="2" filter="url(#m10-glow)"/>
      <!-- Hojas -->
      <ellipse cx="80" cy="160" rx="8" ry="4" fill="rgba(200,80,130,0.3)" transform="rotate(-30 80 160)"/>
      <ellipse cx="90" cy="140" rx="7" ry="3" fill="rgba(200,80,130,0.3)" transform="rotate(-45 90 140)"/>
      <ellipse cx="95" cy="120" rx="6" ry="3" fill="rgba(200,80,130,0.3)" transform="rotate(-20 95 120)"/>
      <!-- Flores -->
      <circle cx="75" cy="150" r="5" fill="none" stroke="rgba(200,80,130,0.5)" stroke-width="1" filter="url(#m10-glow)"/>
      <circle cx="88" cy="130" r="4" fill="none" stroke="rgba(200,80,130,0.5)" stroke-width="1" filter="url(#m10-glow)"/>
      <circle cx="100" cy="110" r="5" fill="none" stroke="rgba(200,80,130,0.5)" stroke-width="1" filter="url(#m10-glow)"/>
      <!-- Ramas superiores -->
      <path d="M 100 108 Q 110 100 120 95 Q 130 90 140 88" 
            fill="none" stroke="rgba(200,80,130,0.5)" stroke-width="1.5"/>
      <!-- Reflejo -->
      <ellipse cx="180" cy="140" rx="30" ry="40" fill="rgba(255,255,255,0.03)"/>
    </svg>
    '''



# ============================================================
# HTML PAGES
# ============================================================

def build_cover():
    return f'''
    <div class="page cover">
      <div class="cover-logo">
        {svg_cover_mirror()}
      </div>
      <div class="cover-line"></div>
      <h1>Espejos Laura</h1>
      <h2>Espejos LED</h2>
      <div class="cover-line"></div>
      <p class="cover-subtitle">Colección Exclusiva</p>
      <div class="cover-contact">
        <p>Contacto: 11 3624-0532</p>
      </div>
    </div>
    '''


def build_product_page(art_code, title, subtitle, svg_content, dimensions, features_html, page_num):
    return f'''
    <div class="page product-page">
      <div class="product-header">
        <p class="product-art">{art_code}</p>
        <h2 class="product-title">{title}</h2>
        <p style="color: #666; font-size: 12px; margin-top: 5px; letter-spacing: 2px;">{subtitle}</p>
      </div>
      <div class="product-render">
        {svg_content}
      </div>
      <div class="product-specs">
        <p class="spec-label">Dimensiones</p>
        <p class="spec-value">{dimensions}</p>
        {features_html}
      </div>
      <div class="page-footer">
        ESPEJOS LAURA &nbsp;&bull;&nbsp; 11 3624-0532 &nbsp;&bull;&nbsp; Pág. {page_num}
      </div>
    </div>
    '''


def features_led():
    return '''
    <div class="product-features">
      <div class="feature">
        <div class="feature-icon">&#9728;</div>
        <div class="feature-text">Luz LED</div>
      </div>
      <div class="feature">
        <div class="feature-icon">&#9889;</div>
        <div class="feature-text">Bajo consumo</div>
      </div>
      <div class="feature">
        <div class="feature-icon">&#10024;</div>
        <div class="feature-text">Alta definición</div>
      </div>
    </div>
    '''


# ============================================================
# GENERACIÓN PRINCIPAL
# ============================================================

def generate_html():
    pages = []
    
    # Portada
    pages.append(build_cover())
    
    # Modelo 2
    pages.append(build_product_page(
        "ART-002", "Espejo Rectangular LED", "Elegancia moderna con iluminación perimetral",
        svg_modelo_2(), "80 × 58 cm", features_led(), 2
    ))
    
    # Modelo 3
    pages.append(build_product_page(
        "ART-003", "Espejo Circular Grecas", "Diseño clásico con marco estilo griego iluminado",
        svg_modelo_3(), "58 cm / 68 cm diámetro", features_led(), 3
    ))
    
    # Modelo 4
    pages.append(build_product_page(
        "ART-004", "Espejo Circular Dorado", "Marco concéntrico dorado con retroiluminación LED",
        svg_modelo_4(), "58 cm / 68 cm diámetro", features_led(), 4
    ))
    
    # Modelo 5
    pages.append(build_product_page(
        "ART-005", "Espejo Circular LED Simple", "Diseño minimalista con borde LED perimetral",
        svg_modelo_5(), "58 cm diámetro", features_led(), 5
    ))
    
    # Modelo 6
    pages.append(build_product_page(
        "ART-006", "Espejo Hello Kitty LED", "Diseño exclusivo con silueta iluminada",
        svg_modelo_6(), "72 × 58 cm", features_led(), 6
    ))
    
    # Modelo 7
    pages.append(build_product_page(
        "ART-007", "Espejo Naturaleza Oriental", "Diseño artístico con ramas y luna creciente",
        svg_modelo_7(), "68 × 68 cm", features_led(), 7
    ))
    
    # Modelo 8
    pages.append(build_product_page(
        "ART-008", "Espejo Cuerpo Entero Clásico", "Rectangular grande con marco ornamental LED",
        svg_modelo_8(), "60 × 150 cm", features_led(), 8
    ))
    
    # Modelo 9
    pages.append(build_product_page(
        "ART-009", "Espejo Arco Segmentado", "Forma de arco con paneles decorativos iluminados",
        svg_modelo_9(), "70 × 160 cm", features_led(), 9
    ))
    
    # Modelo 10
    pages.append(build_product_page(
        "ART-010", "Espejo Floral Femenino", "Diseño artístico con silueta y flores iluminadas",
        svg_modelo_10(), "68 × 68 cm", features_led(), 10
    ))
    
    html = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Catálogo Espejos Laura</title>
<style>
{CSS}
</style>
</head>
<body>
{"".join(pages)}
</body>
</html>'''
    
    return html


def main():
    print("Generando catálogo HTML...")
    html_content = generate_html()
    
    html_path = os.path.join(OUTPUT_DIR, "catalogo.html")
    pdf_path = os.path.join(OUTPUT_DIR, "Catalogo_Espejos_Laura.pdf")
    
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    print(f"HTML guardado: {html_path}")
    
    print("Generando PDF...")
    HTML(string=html_content).write_pdf(pdf_path)
    print(f"PDF generado: {pdf_path}")
    print("¡Catálogo listo!")


if __name__ == "__main__":
    main()
