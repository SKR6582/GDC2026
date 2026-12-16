import sys
import pygame
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TITLE
from engine.input_manager import InputManager
from engine.game_manager import GameManager
from scenes.title_scene import TitleScene

def create_display(fullscreen):
    if fullscreen:
        return pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    return pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))


def blit_scaled(canvas, display):
    dw, dh = display.get_size()
    if (dw, dh) == (SCREEN_WIDTH, SCREEN_HEIGHT):
        display.blit(canvas, (0, 0))
        return

    scale = min(dw / SCREEN_WIDTH, dh / SCREEN_HEIGHT)
    sw = max(1, int(SCREEN_WIDTH * scale))
    sh = max(1, int(SCREEN_HEIGHT * scale))
    ox = (dw - sw) // 2
    oy = (dh - sh) // 2

    display.fill((0, 0, 0))
    scaled = pygame.transform.smoothscale(canvas, (sw, sh))
    display.blit(scaled, (ox, oy))


def main():
    if sys.platform == "win32":
        try:
            import ctypes
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass

    pygame.init()
    pygame.font.init()
    
    is_fullscreen = False
    display = create_display(is_fullscreen)
    canvas = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()
    
    input_mgr = InputManager()
    game = GameManager()
    
    # 타이틀 씬으로 시작
    game.scene_manager.change(TitleScene(game))
    
    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0 # 초 단위 델타 타임
        
        # 1. 이벤트 처리
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                input_mgr.handle_event(event)

        # 2. 업데이트
        input_mgr.update(dt)
        if input_mgr.fullscreen_pressed:
            is_fullscreen = not is_fullscreen
            display = create_display(is_fullscreen)
        if input_mgr.reset_pressed:
            game.state.reset_for_new_game()
            input_mgr.reset_all_states()
            game.scene_manager.change(TitleScene(game))
        game.scene_manager.handle_input(input_mgr)
        game.scene_manager.update(dt)
        
        # 3. 렌더링
        game.scene_manager.draw(canvas)
        blit_scaled(canvas, display)
        pygame.display.flip()
        
        # 일회성 입력 플래그 클리어
        input_mgr.clear_frame_triggers()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
