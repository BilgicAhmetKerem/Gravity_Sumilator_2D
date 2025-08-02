from body import Body

body1 = Body(x=100, y=100, mass=5, radius=5, color=(255, 0, 0))
body2 = Body(x=200, y=100, mass=5, radius=5, color=(255, 0, 0))

print("Beginning accelerations:")
print(f"Body1: ax = {body1.ax}, ay = {body1.ay}")
print(f"Body2: ax = {body2.ax}, ay = {body2.ay}")

# Kütle çekimini uygula
body1.grav_betw_obcjts(body2)
body2.grav_betw_obcjts(body1)

print("\nAccelerations after Force between the objects:")
print(f"Body1: ax = {body1.ax}, ay = {body1.ay}")
print(f"Body2: ax = {body2.ax}, ay = {body2.ay}")