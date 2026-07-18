class Bobject:
    def __init__(self, position, image):
        self.position = position
        self.image = image

        if image:
            self.rect = image.get_rect(topleft=position)
        else:
            self.rect = None

    def blit_image(self, surface, camera_x=0, camera_y=0):
        if self.image:
            surface.blit(
                self.image,
                (
                    self.rect.x - camera_x,
                    self.rect.y - camera_y
                )
            )