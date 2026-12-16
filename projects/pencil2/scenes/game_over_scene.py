import pygame
from settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_RED, COLOR_WHITE,
    COLOR_YELLOW, COLOR_GOLD, TITLE_FONT_SIZE, UI_FONT_SIZE
)
from engine.scene_manager import Scene
from engine.asset_manager import AssetManager


class GameOverScene(Scene):
    """플레이어 사망 시 표시되는 게임 오버 오버레이 씬"""
    def __init__(self, game):
        super().__init__(game)
        self.options = ["현재 방 다시 도전 (Retry)", "타이틀로 돌아가기 (Title)"]
        self.selected_idx = 0

    def handle_input(self, input_mgr):
        move = input_mgr.get_menu_nav_vector()
        if move == (0, -1) or move == (-1, 0):
            self.selected_idx = (self.selected_idx - 1) % len(self.options)
        elif move == (0, 1) or move == (1, 0):
            self.selected_idx = (self.selected_idx + 1) % len(self.options)

        if input_mgr.interact_pressed or input_mgr.attack_pressed:
            if self.selected_idx == 0:
                self.game.state.player_hp = self.game.state.player_max_hp
                self.game.go_to_room(self.game.state.current_room_id)
            else:
                from scenes.title_scene import TitleScene
                self.game.state.reset_for_new_game()
                self.game.scene_manager.change(TitleScene(self.game))

    def draw(self, screen):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((15, 5, 5, 200))
        screen.blit(overlay, (0, 0))

        title_font = AssetManager.get().get_font(TITLE_FONT_SIZE)
        menu_font = AssetManager.get().get_font(UI_FONT_SIZE + 4)
        sub_font = AssetManager.get().get_font(UI_FONT_SIZE)

        t_surf = title_font.render("GAME OVER", True, COLOR_RED)
        screen.blit(t_surf, ((SCREEN_WIDTH - t_surf.get_width()) // 2, 180))

        sub_surf = sub_font.render("연필 캡이 부서졌습니다...", True, COLOR_WHITE)
        screen.blit(sub_surf, ((SCREEN_WIDTH - sub_surf.get_width()) // 2, 240))

        for i, opt in enumerate(self.options):
            is_cur = (i == self.selected_idx)
            color = COLOR_YELLOW if is_cur else (180, 180, 190)
            prefix = "▶ " if is_cur else "   "
            opt_surf = menu_font.render(f"{prefix}{opt}", True, color)
            screen.blit(opt_surf, ((SCREEN_WIDTH - opt_surf.get_width()) // 2, 320 + i * 48))

        guide = sub_font.render("[방향키] 선택  [SPACE / J] 확인", True, COLOR_GOLD)
        screen.blit(guide, ((SCREEN_WIDTH - guide.get_width()) // 2, SCREEN_HEIGHT - 50))
