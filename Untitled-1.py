from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

# Define the "Building Block" class
class Voxel(Button):
    def __init__(self, position=(0,0,0)):
        super().__init__(
            parent=scene,
            position=position,
            model='cube',
            origin_y=0.5,
            texture='white_cube',
            color=color.color(0, 0, random.uniform(0.9, 1.0)),
            highlight_color=color.lime,
        )

    # Logic to build or destroy blocks
    def input(self, key):
        if self.hovered:
            if key == 'left mouse down':  # Build a block
                Voxel(position=self.position + mouse.normal)
            if key == 'right mouse down': # Destroy a block
                destroy(self)

# Create a flat 20x20 floor to start on
for z in range(20):
    for x in range(20):
        Voxel(position=(x, 0, z))

# Add a player with movement controls
player = FirstPersonController()

app.run()
