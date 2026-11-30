import random
import arcade

LARGURA = 800
ALTURA = 600
TAMANHO = 40
COLUNAS = LARGURA // TAMANHO  # 20 colunas (0 a 19)
LINHAS = ALTURA // TAMANHO    # 15 linhas (0 a 14)
VELOCIDADE_PASSO = 0.15


class JogoSnake(arcade.View):
    def __init__(self):
        super().__init__()
        self.background_color = arcade.color.BLACK
        self.comecar_jogo()

    def comecar_jogo(self):
        # Coordenadas inteiras da grade: (coluna, linha)
        self.cobra = [
            (10, 7),
            (9, 7),
            (8, 7),
        ]
        # Direção em células: direita = (+1 coluna, 0 linha)
        self.dx = 1
        self.dy = 0

        self.tempo = 0.0
        self.pontos = 0
        self.game_over = False
        self.comida = self.nova_comida()

    def nova_comida(self):
        while True:
            col = random.randint(0, COLUNAS - 1)
            row = random.randint(0, LINHAS - 1)
            if (col, row) not in self.cobra:
                return (col, row)

    def para_pixels(self, col: int, row: int):
        x = col * TAMANHO + TAMANHO / 2
        y = row * TAMANHO + TAMANHO / 2
        return x, y

    def on_update(self, delta_time: float):
        if self.game_over:
            return

        self.tempo += delta_time
        if self.tempo < VELOCIDADE_PASSO:
            return
        self.tempo = 0.0

        cabeca_col, cabeca_row = self.cobra[0]
        nova_cabeca = (cabeca_col + self.dx, cabeca_row + self.dy)
        ncol, nrow = nova_cabeca

        # Bateu nas bordas da grade?
        if ncol < 0 or ncol >= COLUNAS or nrow < 0 or nrow >= LINHAS:
            self.game_over = True
            return

        # Bateu no próprio corpo?
        if nova_cabeca in self.cobra:
            self.game_over = True
            return

        self.cobra.insert(0, nova_cabeca)

        # Comparação exata entre inteiros (coluna, linha)
        if nova_cabeca == self.comida:
            self.pontos += 1
            self.comida = self.nova_comida()
        else:
            self.cobra.pop()

    def on_key_press(self, key: int, key_modifiers: int):
        if self.game_over and key == arcade.key.R:
            self.comecar_jogo()
            return

        if key in (arcade.key.UP, arcade.key.W) and self.dy == 0:
            self.dx = 0
            self.dy = 1
        elif key in (arcade.key.DOWN, arcade.key.S) and self.dy == 0:
            self.dx = 0
            self.dy = -1
        elif key in (arcade.key.LEFT, arcade.key.A) and self.dx == 0:
            self.dx = -1
            self.dy = 0
        elif key in (arcade.key.RIGHT, arcade.key.D) and self.dx == 0:
            self.dx = 1
            self.dy = 0

    def on_draw(self):
        self.clear()

        # Desenha a comida
        fx, fy = self.para_pixels(*self.comida)
        arcade.draw_rect_filled(
            arcade.rect.XYWH(fx, fy, TAMANHO - 4, TAMANHO - 4),
            arcade.color.RED,
        )

        # Desenha a cobra
        for i, (col, row) in enumerate(self.cobra):
            cx, cy = self.para_pixels(col, row)
            cor = arcade.color.LIME_GREEN if i == 0 else arcade.color.GREEN
            arcade.draw_rect_filled(
                arcade.rect.XYWH(cx, cy, TAMANHO - 4, TAMANHO - 4),
                cor,
            )

        arcade.draw_text(
            f"Pontos: {self.pontos}",
            15,
            ALTURA - 35,
            arcade.color.WHITE,
            20,
        )

        if self.game_over:
            arcade.draw_text(
                "Game Over! Aperte R para reiniciar",
                LARGURA / 2,
                ALTURA / 2,
                arcade.color.WHITE,
                24,
                anchor_x="center",
            )


def main():
    janela = arcade.Window(LARGURA, ALTURA, "Snake Simples")
    jogo = JogoSnake()
    janela.show_view(jogo)
    arcade.run()


if __name__ == "__main__":
    main()