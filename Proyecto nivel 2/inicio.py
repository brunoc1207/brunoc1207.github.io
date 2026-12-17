import os
import sys
import pygame

pygame.init()
ANCHO, ALTO = 900, 640
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption(
    "Capilla del Señor 1871 - Búsqueda de Pistas Históricas"
)

fuente_titulo = pygame.font.SysFont("georgia", 20, bold=True)
fuente_mision = pygame.font.SysFont("georgia", 15, bold=True)
fuente_info_titulo = pygame.font.SysFont("georgia", 18, bold=True)
fuente_info = pygame.font.SysFont("georgia", 15)
fuente_btn = pygame.font.SysFont("georgia", 17, bold=True)
fuente_btn_chico = pygame.font.SysFont("georgia", 14, bold=True)

CARPETA_BASE = os.path.dirname(os.path.abspath(__file__))


def dibujar_fondo_imprenta(surf):
    surf.fill((45, 30, 20))
    pygame.draw.rect(surf, (68, 46, 32), (0, 60, ANCHO, 420))
    pygame.draw.rect(surf, (20, 32, 54), (70, 110, 140, 180))
    pygame.draw.rect(surf, (110, 72, 42), (70, 110, 140, 180), 6)
    pygame.draw.circle(surf, (245, 232, 160), (170, 150), 18)
    pygame.draw.rect(surf, (28, 28, 30), (310, 140, 280, 320), border_radius=8)
    pygame.draw.rect(surf, (55, 55, 60), (330, 160, 240, 120))
    pygame.draw.line(surf, (195, 150, 45), (450, 120), (450, 260), 10)
    pygame.draw.rect(surf, (95, 60, 32), (120, 440, 660, 110))
    pygame.draw.line(surf, (55, 34, 18), (120, 440), (780, 440), 5)


def dibujar_fondo_parroquia(surf):
    surf.fill((34, 52, 82))
    pygame.draw.rect(surf, (46, 82, 42), (0, 380, ANCHO, 260))
    pygame.draw.polygon(
        surf, (145, 120, 88), [(380, 380), (520, 380), (680, 640), (220, 640)]
    )
    pygame.draw.rect(surf, (232, 218, 190), (310, 170, 280, 210))
    pygame.draw.polygon(
        surf, (205, 188, 155), [(300, 170), (450, 100), (600, 170)]
    )
    pygame.draw.rect(surf, (232, 218, 190), (415, 65, 70, 55))
    pygame.draw.line(surf, (245, 210, 90), (450, 35), (450, 65), 4)
    pygame.draw.line(surf, (245, 210, 90), (440, 45), (460, 45), 4)
    pygame.draw.rect(
        surf,
        (82, 48, 24),
        (420, 290, 60, 90),
        border_top_left_radius=30,
        border_top_right_radius=30,
    )
    for x in (160, 740):
        pygame.draw.rect(surf, (78, 52, 28), (x - 10, 310, 20, 80))
        pygame.draw.circle(surf, (42, 95, 38), (x, 270), 65)


def dibujar_fondo_estacion(surf):
    surf.fill((72, 118, 165))
    pygame.draw.rect(surf, (92, 88, 82), (0, 410, ANCHO, 230))
    pygame.draw.line(surf, (45, 45, 48), (0, 510), (ANCHO, 510), 6)
    pygame.draw.line(surf, (45, 45, 48), (0, 545), (ANCHO, 545), 6)
    pygame.draw.rect(surf, (148, 58, 44), (240, 160, 420, 250))
    pygame.draw.polygon(
        surf, (65, 45, 40), [(220, 160), (450, 95), (680, 160)]
    )
    for vx in (280, 560):
        pygame.draw.rect(surf, (235, 235, 230), (vx, 200, 55, 85), 4)
    pygame.draw.rect(surf, (75, 45, 25), (415, 290, 70, 120))


def dibujar_objeto(surf, tipo, rect):
    s = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
    if tipo == "plomo":
        pygame.draw.rect(
            s, (85, 88,92,145), (0, 0, rect.width, rect.height), border_radius=2
        )
    elif tipo == "tinta":
        pygame.draw.rect(
            s, (28, 32, 48, 93), (4, 5, rect.width - 8, rect.height - 5), border_radius=3
        )
    elif tipo == "boleto":
        pygame.draw.rect(
            s, (195, 180, 150, 95), (0, 0, rect.width, rect.height)
        )
    elif tipo == "sello":
        pygame.draw.circle(
            s, (120, 35, 30, 80), (rect.width // 2, rect.height // 2), 9
        )
    elif tipo == "moneda":
        pygame.draw.circle(
            s, (145, 115, 45, 120), (rect.width // 2, rect.height // 2), 8
        )
    elif tipo == "caja":
        pygame.draw.rect(
            s, (95, 62, 34, 115), (0, 0, rect.width, rect.height)
        )
        pygame.draw.rect(
            s, (55, 35, 18, 200), (0, 0, rect.width, rect.height), 1
        )
    elif tipo == "linterna":
        pygame.draw.rect(
            s, (45, 45, 48, 185), (4, 2, rect.width - 8, rect.height - 2)
        )
        pygame.draw.circle(
            s, (210, 180, 80, 160), (rect.width // 2, rect.height // 2), 4
        )
    surf.blit(s, rect.topleft)


ESCENAS = [
    {
        "titulo": "1. Museo del Periodismo Bonaerense (1871)",
        "archivo": "imprenta.jpg",
        "dibujar_fondo": dibujar_fondo_imprenta,
        "mision": "DIFÍCIL: Busca 3 pistas camufladas (tipos de plomo, frasco de tinta y boleto).",
        "pistas": [
            {
                "nombre": "Componedor con tipos de plomo",
                "tipo": "plomo",
                "rect": pygame.Rect(342, 265, 28, 14),
            },
            {
                "nombre": "Frasco de tinta francesa",
                "tipo": "tinta",
                "rect": pygame.Rect(148, 495, 22, 24),
            },
            {
                "nombre": "Boleto con barro del Arroyo",
                "tipo": "boleto",
                "rect": pygame.Rect(712, 448, 26, 13),
            },
        ],
        "mensaje_final": "¡Encontraste las 3 pistas ocultas! El rastro lleva hacia la plaza.",
        "texto_siguiente": "Seguir pista hacia la Parroquia ->",
        "destino": 1,
        "info_titulo": "DATOS HISTÓRICOS: MUSEO DEL PERIODISMO BONAERENSE",
        "info": [
            "• Ubicación: Rivadavia 489 (esq. Mitre), frente a la plaza principal.",
            "• Casona de barro construida en 1850 por Manuel Cruz y Gregoria Figueras.",
            "• El 19 de junio de 1871 nació aquí 'El Monitor de la Campaña', el",
            "  primer periódico rural de la provincia de Buenos Aires.",
            "• Fundado por Manuel Cruz y Carlos Lemée durante la fiebre amarilla.",
            "• Conserva la prensa francesa 'Marinoni' original (132 ediciones).",
            "• Declarado Bien de Interés Histórico Nacional en 1994.",
        ],
    },
    {
        "titulo": "2. Parroquia Exaltación de la Cruz (1866)",
        "archivo": "iglesia,jpg.jpg",
        "dibujar_fondo": dibujar_fondo_parroquia,
        "mision": "DIFÍCIL: Busca 3 pistas camufladas (sello rojo, moneda dorada y boleto).",
        "pistas": [
            {
                "nombre": "Sello de cera parroquial",
                "tipo": "sello",
                "rect": pygame.Rect(462, 355, 20, 20),
            },
            {
                "nombre": "Moneda antigua del Puente Viejo",
                "tipo": "moneda",
                "rect": pygame.Rect(195, 378, 18, 18),
            },
            {
                "nombre": "Boleto de tren hacia el norte",
                "tipo": "boleto",
                "rect": pygame.Rect(615, 520, 25, 13),
            },
        ],
        "mensaje_final": "¡Todas las pistas halladas! El sospechoso huyó rumbo a las vías.",
        "texto_siguiente": "Correr hacia la Estación ->",
        "destino": 2,
        "info_titulo": "DATOS HISTÓRICOS: PARROQUIA EXALTACIÓN DE LA CRUZ",
        "info": [
            "• Ubicación: Frente a la Plaza San Martín (antiguo camposanto hasta 1870).",
            "• Alzada sobre el oratorio de Francisco Casco de Mendoza (1730), cuyo",
            "  oratorio fue elevado a Viceparroquia el 14 de septiembre de 1735.",
            "• El templo actual fue inaugurado el 4 de diciembre de 1866 bajo el",
            "  diseño de los arquitectos ingleses Hunt y Sherarder.",
            "• Alberga un Altar Mayor dorado a la hoja y el Altar de la Pasión",
            "  con dos astillas auténticas de la Santa Cruz como reliquia.",
        ],
    },
    {
        "titulo": "3. Estación Capilla del Señor - Línea Mitre (1892)",
        "archivo": "tren,jpg.webp",
        "dibujar_fondo": dibujar_fondo_estacion,
        "mision": "DIFÍCIL: Busca 3 pistas camufladas (caja de madera, linterna y molde).",
        "pistas": [
            {
                "nombre": "Caja de madera en el andén",
                "tipo": "caja",
                "rect": pygame.Rect(248, 382, 28, 22),
            },
            {
                "nombre": "Linterna ferroviaria apagada",
                "tipo": "linterna",
                "rect": pygame.Rect(488, 375, 20, 24),
            },
            {
                "nombre": "Molde de plomo con el titular principal",
                "tipo": "plomo",
                "rect": pygame.Rect(735, 515, 28, 14),
            },
        ],
        "mensaje_final": "¡MISIÓN CUMPLIDA! Recuperaste los tipos y 'El Monitor' saldrá a la calle.",
        "texto_siguiente": "¡Caso resuelto! Volver a jugar",
        "destino": 0,
        "info_titulo": "DATOS HISTÓRICOS: ESTACIÓN CAPILLA DEL SEÑOR (MITRE)",
        "info": [
            "• Ubicación: Sector norte del casco histórico de Capilla del Señor.",
            "• Inaugurada el 1° de julio de 1892 por el Ferrocarril Central Argentino",
            "  en el ramal que unía Victoria con Pergamino.",
            "• Destaca por su arquitectura ferroviaria británica de dos plantas,",
            "  ladrillos a la vista, aleros de madera calada y tejas.",
            "• Convivió con la estación 'Capilla' del Ferrocarril Urquiza (1886).",
            "• En su época de apogeo operó más de 80 trenes diarios.",
        ],
    },
]
def obtener_fondo(escena):
    ruta_completa = os.path.join(CARPETA_BASE, escena["archivo"])
    if os.path.exists(ruta_completa):
        imagen = pygame.image.load(ruta_completa).convert()
        return pygame.transform.smoothscale(imagen, (ANCHO, ALTO))
    superficie = pygame.Surface((ANCHO, ALTO))
    escena["dibujar_fondo"](superficie)
    return superficie

def ejecutar_juego():
    escena_actual = 0
    mostrar_info = False
    encontradas = set()
    ultimo_hallazgo = ""
    aviso_error = 0
    tiempo_restante = 60.0
    lupa_usada_en_escena = False
    mostrar_lupa_temp = 0
    cache_imagenes = {}
    reloj = pygame.time.Clock()

    while True:
        dt = reloj.tick(30) / 1000.0
        escena = ESCENAS[escena_actual]
        pistas = escena["pistas"]
        todas_encontradas = len(encontradas) == len(pistas)
        pos_mouse = pygame.mouse.get_pos()

        if not todas_encontradas and not mostrar_info and tiempo_restante > 0:
            tiempo_restante = max(0.0, tiempo_restante - dt)

        if aviso_error > 0:
            aviso_error -= dt
        if mostrar_lupa_temp > 0:
            mostrar_lupa_temp -= dt

        if escena_actual not in cache_imagenes:
            cache_imagenes[escena_actual] = obtener_fondo(escena)

        pantalla.blit(cache_imagenes[escena_actual], (0, 0))

        for i, pista in enumerate(pistas):
            rect = pista["rect"]
            dibujar_objeto(pantalla, pista["tipo"], rect)

            if i in encontradas and not mostrar_info:
                pygame.draw.rect(
                    pantalla, (120, 235, 130), rect.inflate(8, 8), width=2, border_radius=4
                )
            elif mostrar_lupa_temp > 0 and not mostrar_info:
                pygame.draw.circle(pantalla, (255, 225, 110), rect.center, 22, 2)

       #reloj
        barra_sup = pygame.Surface((ANCHO, 54), pygame.SRCALPHA)
        barra_sup.fill((15, 10, 5, 230))
        pantalla.blit(barra_sup, (0, 0))

        color_tiempo = (255, 95, 95) if tiempo_restante <= 15 else (245, 222, 179)
        titulo_con_contador = (
            f"{escena['titulo']}  [{len(encontradas)}/3]  |  Tiempo: {int(tiempo_restante)}s"
        )
        render_titulo = fuente_titulo.render(titulo_con_contador, True, color_tiempo)
        pantalla.blit(render_titulo, (16, 15))

        # Botón Lupa 
        rect_btn_lupa = pygame.Rect(ANCHO - 355, 10, 140, 34)
        color_lupa = (70, 70, 70) if lupa_usada_en_escena else (115, 60, 26)
        pygame.draw.rect(pantalla, color_lupa, rect_btn_lupa, border_radius=6)
        txt_lupa = "Sin lupa" if lupa_usada_en_escena else "Pista (1 uso)"
        render_lupa = fuente_btn_chico.render(txt_lupa, True, (255, 250, 240))
        pantalla.blit(
            render_lupa,
            (
                rect_btn_lupa.centerx - render_lupa.get_width() // 2,
                rect_btn_lupa.centery - render_lupa.get_height() // 2,
            ),
        )

        # Botón Historia [I]
        rect_btn_info = pygame.Rect(ANCHO - 205, 10, 190, 34)
        pygame.draw.rect(pantalla, (115, 60, 26), rect_btn_info, border_radius=6)
        render_toggle = fuente_btn_chico.render(
            "Ocultar Historia [I]" if mostrar_info else "Ver Historia [I]",
            True,
            (255, 250, 240),
        )
        pantalla.blit(
            render_toggle,
            (
                rect_btn_info.centerx - render_toggle.get_width() // 2,
                rect_btn_info.centery - render_toggle.get_height() // 2,
            ),
        )

        # Ficha histórica
        if mostrar_info:
            panel_ancho, panel_alto = 780, 330
            panel_x, panel_y = (ANCHO - panel_ancho) // 2, (ALTO - panel_alto) // 2 - 15
            tarjeta = pygame.Surface((panel_ancho, panel_alto), pygame.SRCALPHA)
            tarjeta.fill((20, 14, 9, 238))
            pantalla.blit(tarjeta, (panel_x, panel_y))
            pygame.draw.rect(
                pantalla, (212, 175, 115), (panel_x, panel_y, panel_ancho, panel_alto), 2, border_radius=10
            )
            render_sub = fuente_info_titulo.render(escena["info_titulo"], True, (242, 196, 109))
            pantalla.blit(render_sub, (panel_x + 25, panel_y + 18))
            for idx_l, linea in enumerate(escena["info"]):
                pantalla.blit(
                    fuente_info.render(linea, True, (245, 238, 225)),
                    (panel_x + 25, panel_y + 62 + idx_l * 30),
                )

        # Barra inferior
        barra_inf = pygame.Surface((ANCHO, 86), pygame.SRCALPHA)
        barra_inf.fill((15, 10, 5, 230))
        pantalla.blit(barra_inf, (0, ALTO - 86))

        rect_accion = pygame.Rect(ANCHO // 2 - 190, ALTO - 48, 380, 38)

        if tiempo_restante <= 0 and not todas_encontradas:
            render_fin = fuente_mision.render(
                "¡SE ACABÓ EL TIEMPO! El saboteador escapó con los tipos de imprenta.",
                True,
                (255, 100, 100),
            )
            pantalla.blit(render_fin, (ANCHO // 2 - render_fin.get_width() // 2, ALTO - 76))
            pygame.draw.rect(pantalla, (145, 45, 45), rect_accion, border_radius=8)
            render_reint = fuente_btn.render("Reintentar esta escena", True, (255, 255, 255))
            pantalla.blit(
                render_reint,
                (rect_accion.centerx - render_reint.get_width() // 2, rect_accion.centery - render_reint.get_height() // 2),
            )
        elif not todas_encontradas:
            render_mision = fuente_mision.render(escena["mision"], True, (255, 215, 115))
            pantalla.blit(render_mision, (ANCHO // 2 - render_mision.get_width() // 2, ALTO - 72))
            if aviso_error > 0:
                render_err = fuente_btn_chico.render(
                    "¡Clic fallido! Penalización: -5 segundos", True, (255, 105, 105)
                )
                pantalla.blit(render_err, (ANCHO // 2 - render_err.get_width() // 2, ALTO - 38))
            elif ultimo_hallazgo:
                render_ok = fuente_btn_chico.render(
                    f"Pista hallada: {ultimo_hallazgo}", True, (155, 235, 155)
                )
                pantalla.blit(render_ok, (ANCHO // 2 - render_ok.get_width() // 2, ALTO - 38))
        else:
            render_ok = fuente_btn_chico.render(escena["mensaje_final"], True, (155, 235, 155))
            pantalla.blit(render_ok, (ANCHO // 2 - render_ok.get_width() // 2, ALTO - 76))
            pygame.draw.rect(pantalla, (38, 94, 50), rect_accion, border_radius=8)
            render_sig = fuente_btn.render(escena["texto_siguiente"], True, (255, 255, 255))
            pantalla.blit(
                render_sig,
                (rect_accion.centerx - render_sig.get_width() // 2, rect_accion.centery - render_sig.get_height() // 2),
            )

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_i:
                mostrar_info = not mostrar_info
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if rect_btn_info.collidepoint(evento.pos):
                    mostrar_info = not mostrar_info
                elif rect_btn_lupa.collidepoint(evento.pos) and not lupa_usada_en_escena and not todas_encontradas:
                    lupa_usada_en_escena = True
                    mostrar_lupa_temp = 2.0
                elif tiempo_restante <= 0 and not todas_encontradas and rect_accion.collidepoint(evento.pos):
                    encontradas, ultimo_hallazgo, tiempo_restante, lupa_usada_en_escena = set(), "", 60.0, False
                elif not todas_encontradas and not mostrar_info and tiempo_restante > 0 and 54 < evento.pos[1] < ALTO - 86:
                    acerto = False
                    for i, pista in enumerate(pistas):
                        if i not in encontradas and pista["rect"].inflate(6, 6).collidepoint(evento.pos):
                            encontradas.add(i)
                            ultimo_hallazgo = pista["nombre"]
                            acerto = True
                            break
                    if not acerto:
                        tiempo_restante = max(0.0, tiempo_restante - 5.0)
                        aviso_error = 1.2
                elif todas_encontradas and rect_accion.collidepoint(evento.pos):
                    escena_actual = escena["destino"]
                    encontradas, ultimo_hallazgo, mostrar_info, tiempo_restante, lupa_usada_en_escena = set(), "", False, 60.0, False

        pygame.display.flip()


if __name__ == "__main__":
    ejecutar_juego()