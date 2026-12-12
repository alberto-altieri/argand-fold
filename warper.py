import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animator

x_extent = 2
y_extent = 1.5
spacing = .2
n_frames = 180


def smoothfunc(t):
   return t * t * (3 - 2*t)

def plane(x_extent, y_extent, spacing, resolution, colors = True, polar = False, wide = 2, unitCircle = False):
   if wide:
      x_extent = wide*x_extent
      y_extent = wide*y_extent
   if colors:
      blue = "tab:blue"
      red = "tab:red"
   else:
      blue = red = "black"
   grid = []
   if not polar:
      x = np.linspace(-x_extent, x_extent, resolution)
      y = np.linspace(-y_extent, y_extent, resolution)

      # number of rows and colums to mantain a square pattern
      nx = int(np.floor(x_extent / spacing + 1e-9))
      ny = int(np.floor(y_extent / spacing + 1e-9))

      #horizontal lines: [Im] constant and [Re] varies
      for m in range(-ny, ny + 1):
         if m != 0:
            grid.append((x + 1j * m * spacing, blue))

      #vertical lines: [Re] constant and [Im] varies
      for k in range(-nx, nx + 1):
         if k != 0:
            grid.append((k * spacing + 1j * y, red))

      #axes drawn in black
      grid.append((x , "black"))
      grid.append((1j * y, "black"))
   else:
      #number of rays
      n_rays = int(np.floor(24/spacing + 1e-9) + 1)

      # radius needed to cover the corners of the view window
      R = np.hypot(x_extent, y_extent)
      theta = np.linspace(0, 2 * np.pi, resolution)
      r = np.linspace(-R, R, resolution)

      # circles: radius = k * spacing
      for k in range(1, int(np.floor(R / spacing + 1e-9)) + 1):
         grid.append((k * spacing * np.exp(1j * theta), blue))

      # rays: straight lines through the origin, equal angle steps
      # n_rays must be even so that the Re and Im axes are among them
      for ang in np.linspace(0, np.pi, n_rays, endpoint=False):
         grid.append((r * np.exp(1j * ang), red))

      # axes
      grid.append((r + 0j, "black"))
      grid.append((1j * r, "black"))

   if unitCircle:
      theta = np.linspace(0, 2 * np.pi, 400)
      grid.append((np.exp(1j * theta), "black"))


   return grid

def riemann(z, depth):
   if depth <= 1:
      return 1
   else:
      return 1/(z**depth) + riemann(z, depth - 1)

def f(z):
   return riemann(z, 10)

name = input("Function name: ")
wideness = input("Insert Wideness factor: ")
resolution = input("Insert Resolution factor: ")

grid = plane(x_extent, y_extent, spacing, int(resolution), unitCircle=True, wide = int(wideness))

fig, ax = plt.subplots(figsize=(11, 11))

def singleframe(): #this function only draws the final frame
   ax.clear()
   ax.set_aspect("equal")
   ax.set_xlim(-x_extent, x_extent)
   ax.set_ylim(-y_extent, y_extent)
   ax.axhline(0, color="gray", lw=0.5)
   ax.axvline(0, color="gray", lw=0.5)
   ax.set_xlabel("Re")
   ax.set_ylabel("Im")

   for z, color in grid:
      z = f(z)
      ax.plot(z.real, z.imag, color=color, lw=1.0)

def updater(frame): #this function updates each frame
   t = frame / (n_frames - 1)
   
   ax.clear()
   ax.set_aspect("equal")
   ax.set_xlim(-x_extent, x_extent)
   ax.set_ylim(-y_extent, y_extent)
   ax.axhline(0, color="gray", lw=0.5)
   ax.axvline(0, color="gray", lw=0.5)
   ax.set_xlabel("Re")
   ax.set_ylabel("Im")
   
   for z, color in grid:
      #z = z + smoothfunc(t)*(f(z) - z)
      z = z + smoothfunc(t)*(f(z) - z)
      #z = z * (f(z) / z) ** t
      ax.plot(z.real, z.imag, color=color, lw=1.0)

   print(f"Frame: {frame}\n")


anim = animator.FuncAnimation(fig, updater, frames = n_frames, interval = 33)

#Exporting Video
print(f"Exporting Video:\n")
anim.save(f"gallery/videos/{name}.mp4", writer="ffmpeg", fps=30)
print(f"\nVideo is exported!")

#Exporting Gif
print(f"Exporting Gif:\n")
anim.save(f"gallery/gifs/{name}.gif", writer="pillow", fps=30)
print(f"\ngif is exported!")

#singleframe()
#plt.show()

print(f"\n\ndone!")