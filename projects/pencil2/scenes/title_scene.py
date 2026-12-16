import pygame
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_GOLD, COLOR_WHITE,
    COLOR_YELLOW, COLOR_BLACK, TITLE_FONT_SIZE, UI_FONT_SIZE
)
from engine.scene_manager import Scene
from engine.asset_manager import AssetManager

class TitleScene(Scene):
    """메인 타이틀 화면"""
    def __init__(self, game):
        super().__init__(game)
        self.options = ["새 게임 시작 (New Game)"]
        self.selected_idx = 0

    def handle_input(self, input_mgr):
        if input_mgr.interact_pressed or input_mgr.attack_pressed:
            self.game.state.reset_for_new_game()
            self.game.go_to_room("room_1")

    def update(self, dt):
        pass

    def draw(self, screen):
        screen.fill((20, 15, 12)) # 짙은 우드 톤

        title_font = AssetManager.get().get_font(TITLE_FONT_SIZE)
        menu_font = AssetManager.get().get_font(UI_FONT_SIZE + 4)
        sub_font = AssetManager.get().get_font(UI_FONT_SIZE)

        # 1. 타이틀 로고
        t1 = title_font.render("PENCIL 2", True, COLOR_GOLD)
        t2 = sub_font.render("— The Desk Adventure —", True, (200, 180, 140))
        
        screen.blit(t1, ((SCREEN_WIDTH - t1.get_width()) // 2, 120))
        screen.blit(t2, ((SCREEN_WIDTH - t2.get_width()) // 2, 180))

        # 2. 시작 버튼
        for i, opt in enumerate(self.options):
            txt = menu_font.render(f"▶ {opt}", True, COLOR_YELLOW)
            screen.blit(txt, ((SCREEN_WIDTH - txt.get_width()) // 2, 310 + i * 48))

        # 3. 바닥 조작 안내
        foot_txt = sub_font.render("[SPACE / J] 게임 시작  |  [F11 / Alt+Enter] 전체화면  |  [F5] 리셋", True, (130, 130, 140))
        screen.blit(foot_txt, ((SCREEN_WIDTH - foot_txt.get_width()) // 2, SCREEN_HEIGHT - 40))
