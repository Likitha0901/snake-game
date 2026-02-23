from PIL import Image
import urllib.request
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Load rose image from URL
url = 'https://upload.wikimedia.org/wikipedia/commons/thumb/6/6e/Rose_pink_rose_flower.jpg/320px-Rose_pink_rose_flower.jpg'
with urllib.request.urlopen(url) as response:
    rose_img = Image.open(response)
    rose_img = rose_img.resize((640, 480))  # Resize to fit background
    rose_array = np.array(rose_img)

# Create heart shape
t = np.linspace(0, 2 * np.pi, 1000)
x = 16 * np.sin(t)**3
y = 13 * np.cos(t) - 5 * np.cos(2*t) - 2 * np.cos(3*t) - np.cos(4*t)

fig, ax = plt.subplots()
fig.patch.set_facecolor('#ffc0cb')  # Pink background
ax.set_facecolor('#ffc0cb')
ax.imshow(rose_array, extent=[-20, 20, -20, 20], aspect='auto', alpha=0.4)  # Add rose background with transparency
line, = ax.plot([], [], color='#ffb6c1', linewidth=4)  # Light pink heart outline

def init():
    ax.set_xlim(-20, 20)
    ax.set_ylim(-20, 20)
    ax.axis('off')  # Hide axes
    return line,

def update(frame):
    line.set_data(x[:frame], y[:frame])
    return line,

ani = FuncAnimation(fig, update, frames=len(x), init_func=init, blit=True, interval=1)

plt.show()
