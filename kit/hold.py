"""Things in hands. held(act, 'Slipper', 'r') after act.solve/apply -> world matrix for the prop.
Pose extras: ('P1', dict(add=LOOK_GLASS)) puts the right hand where the thing reads well; use left(EXTRA) for the left hand."""
import math
from mathutils import Matrix, Vector as V
LOOK_GLASS = dict(hr=(-.055, -.23, .745), dr=(.35, -1, .1), nr=(1, .35, 0), er=(-1, .2, -.7))
SHOW = dict(hr=(-.24, -.17, .60), dr=(-.1, -1, .15), nr=(1, 0, 0), er=(-1, .2, -.6))          # flag, phone or tool held up beside the body
EAR = dict(hr=(-.150, -.025, .845), dr=(.10, -.12, 1), nr=(1, 0, 0), er=(-1, -.3, -.5))        # phone at the ear
MOUTH = dict(hr=(-.10, -.185, .77), dr=(.25, -.1, 1), nr=(.3, -1, 0), er=(-1, .1, -.6))        # smile card in front of the mouth
HOLD2 = dict(hr=(-.055, -.245, .60), hl=(.055, -.245, .60), dr=(.25, -1, .1), dl=(-.25, -1, .1), nr=(0, -.1, 1), nl=(0, -.1, 1), er=(-1, .1, -.6), el=(1, .1, -.6))   # something lies on both hands in front
UP2 = dict(hr=(-.13, -.05, 1.02), hl=(.13, -.05, 1.02), dr=(.1, -.1, 1), dl=(-.1, -.1, 1), nr=(1, 0, 0), nl=(-1, 0, 0), er=(-1, -.2, 0), el=(1, -.2, 0))   # carried over the head
BACK2 = dict(hr=(-.05, .15, .48), hl=(.05, .15, .48), dr=(.7, .2, -.5), dl=(-.7, .2, -.5), nr=(0, 1, 0), nl=(0, 1, 0), er=(-1, .5, .2), el=(1, .5, .2))   # behind the back
SLIPOUT = dict(hr=(-.285, -.10, .53), dr=(-.75, -.30, -.42), nr=(-.1, -1, .3), er=(-.3, .6, 1))   # big slipper kept away from the body
def left(e): return {k[:-1] + 'l': (-v[0], v[1], v[2]) for k, v in e.items()}
def held(act, name, side='r', size=1.0):
    H = act.hand[side]; X, Y, Z = (H.to_3x3().col[i].normalized() for i in range(3)); T = Z if side == 'r' else -Z; k = act.size; p = H.translation; S = Matrix.Scale(k * size, 4)
    def m(x, z, at): z = z.normalized(); x = (x - z * x.dot(z)).normalized(); R = Matrix((x, z.cross(x), z)).transposed().to_4x4(); return Matrix.Translation(at) @ R @ S
    if name == 'Magnifier': return m(X.cross(T), T, p + Y * .036 * k)
    if name in ('Flag', 'FlagDroop'): return m(-X if side == 'r' else X, T, p + Y * .034 * k)
    if name == 'Slipper':  # heel in the hand, toe past the fingers, sole turned to the target
        z = -Y; y = -X; R = Matrix((y.cross(z), y, z)).transposed().to_4x4(); return Matrix.Translation(p + Y * .034 * k) @ R @ S @ Matrix.Translation((0, -.075, 0))
    if name == 'Phone':  # stands along the fingers, back in the palm
        z = X; y = -Y; return Matrix.Translation(p + Y * .036 * k) @ Matrix((y.cross(z), y, z)).transposed().to_4x4() @ S @ Matrix.Translation((0, 0, -.15))
    if name == 'Remote': z = X; y = -Y; return Matrix.Translation(p + Y * .03 * k) @ Matrix((y.cross(z), y, z)).transposed().to_4x4() @ S @ Matrix.Rotation(math.pi / 2, 4, 'X')
    if name == 'Shovel':  # lower hand = r, upper hand = l
        a, b = act.hand['r'].translation, act.hand['l'].translation; return m(X, b - a, a) @ Matrix.Translation((0, 0, -.22))
    if name == 'SmileCard': return act.head @ Matrix.Translation((0, -.165, .805)) @ Matrix.Scale(size, 4)
    a, b = act.hand['r'].translation, act.hand['l'].translation; r = act.root.to_3x3().normalized().to_4x4(); return Matrix.Translation((a + b) / 2 + V((0, 0, .035 * k))) @ r @ S   # both hands: lies on top of the two hands
