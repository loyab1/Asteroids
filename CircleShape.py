import pygame

class CircleShape(pygame.sprite.Sprite):
    #Class Level type hint
    containers: tuple[pygame.sprite.Group,...]

    def __init(self, x: float, y:float, radius: float) -> None:
        if hasattr(self, "containers"):
            #Unpacks the container into a tuple using *
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x,y)
        self.velocity = pygame.Vector2(0,0)
        self.radius = radius

     def draw(self, screen:pygame.Surface) -> None:
         pass

     def update(self, dt:float) -> None:
         pass
