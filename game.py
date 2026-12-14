import streamlit as st
import pygame
import sys

pygame.init()
WIDTH, HEIGHT = 700, 450
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("เกมลากเส้นจับคู่")
font = pygame.font.SysFont("tahoma", 24)

left_items = [
    {"id": "cat", "label": "แมว", "pos": (140, 120)},
    {"id": "dog", "label": "สุนัข", "pos": (140, 230)},
    {"id": "bird", "label": "นก", "pos": (140, 340)},
]

right_items = [
    {"id": "dog", "label": "โฮ่ง โฮ่ง", "pos": (540, 120)},
    {"id": "bird", "label": "จิ๊บ จิ๊บ", "pos": (540, 230)},
    {"id": "cat", "label": "เหมียว", "pos": (540, 340)},
]

dragging_from = None
mouse_pos = (0, 0)
matched_pairs = []  # เก็บคู่ (start_pos, end_pos) ที่จับคู่ถูกแล้ว
hit_radius = 28


def find_item_at(pos, items):
    for item in items:
        ix, iy = item["pos"]
        if (pos[0] - ix) ** 2 + (pos[1] - iy) ** 2 <= hit_radius ** 2:
            return item
    return None


clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            dragging_from = find_item_at(event.pos, left_items)
            mouse_pos = event.pos
        elif event.type == pygame.MOUSEMOTION:
            mouse_pos = event.pos
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if dragging_from:
                target = find_item_at(event.pos, right_items)
                if target and target["id"] == dragging_from["id"]:
                    pair = (dragging_from["pos"], target["pos"])
                    if pair not in matched_pairs:
                        matched_pairs.append(pair)
            dragging_from = None

    screen.fill((250, 250, 252))

    # วาดเส้นที่จับคู่สำเร็จแล้ว
    for start, end in matched_pairs:
        pygame.draw.line(screen, (34, 197, 94), start, end, 5)

    # วาดเส้นที่กำลังลากอยู่
    if dragging_from:
        pygame.draw.line(screen, (59, 130, 246), dragging_from["pos"], mouse_pos, 4)

    # วาดจุดและข้อความฝั่งซ้าย-ขวา
    for item in left_items + right_items:
        pygame.draw.circle(screen, (30, 41, 59), item["pos"], 12)
        text_surf = font.render(item["label"], True, (15, 23, 42))
        screen.blit(text_surf, (item["pos"][0] - 45, item["pos"][1] - 42))

    if len(matched_pairs) == len(left_items):
        win_surf = font.render("จับคู่ครบแล้ว! เก่งมาก", True, (22, 163, 74))
        screen.blit(win_surf, (WIDTH // 2 - 110, 25))

    pygame.display.flip()
    clock.tick(60)
