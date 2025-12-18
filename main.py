import pygame as pg # PyGame をインポートし、pg という名前で使えるようにする。
import sys          # sys モジュールをインポートする（終了処理で使う）。

# 1. ゲームの準備をする。
pg.init()
screen = pg.display.set_mode((800, 600))
clock = pg.time.Clock()
player = pg.image.load(sys.argv[1])
ix, iy = 1, 0
GW, GH = (player.get_rect().width / 3, player.get_rect().height / 4)
dx, dy = 0, 0
rect = pg.Rect(0, 0, 32, 32)

# 2. メインループ
while True:
    # 2-1 画面を初期化する。
    screen.fill(pg.Color("WHITE"))  # 画面を白色で塗りつぶす。

    # 2-3. 絵を描いたり、判定したりする。
    keys = pg.key.get_pressed()
    if keys[pg.K_UP]:
        dx, dy, iy = 0, -1, 3
    elif keys[pg.K_DOWN]:
        dx, dy, iy = 0, 1, 0
    elif keys[pg.K_LEFT]:
        dx, dy, iy = -1, 0, 1
    elif keys[pg.K_RIGHT]:
        dx, dy, iy = 1, 0, 2
    else:
        dx, dy = 0, 0
    
    if keys[pg.K_LSHIFT] or keys[pg.K_RSHIFT]:
        dx = dx * 5
        dy = dy * 5

    nbox = rect.move(dx, dy)
    if screen.get_rect().contains(nbox):
        rect = nbox
    screen.blit(player, rect, (ix * GW, iy * GH, GW, GH))

    # 2-4. 画面を表示する。
    pg.display.update()
    clock.tick(60) # 画面の更新を1秒間に60回以下のスピードに設定する。

    # 2-5. 閉じるボタンが押されたら終了する。
    for event in pg.event.get():  # イベント一覧を取得して、各イベントを調べる。
        if event.type == pg.QUIT: # もし、閉じるボタンが押されたら。
            pg.quit()             # PyGame を終了する。これだけではウィンドウは閉じない。
            sys.exit()            # ウィンドウを閉じて、プログラムを終了する。
