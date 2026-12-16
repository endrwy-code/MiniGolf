// Hole 8, Hot Dog Cart: a simple 3D model of the pilot hole, for picturing it (not a build drawing).
// Same numbers as pilot/hole8-step-by-step.md and tools/make_pilot_hole.py. Sizes in mm.
// Axes here: x along the hole from the tee end, y across (left rail at y = 900, right rail at y = 0,
// so y = 900 - z of the step-by-step file), z up from the floor (final heights, on 3 mm pads).
// Render the pictures with:  python3 tools/make_pilot_views.py
view = "hole";        // "hole" (assembled) or "deck" (how a deck module is built)

L1 = 2440; L2 = 1215; LT = L1 + L2; W = 900;
R0 = 3; TOP = 70; SURF = 74; RTOP = 174; CTOP = 186;
KINK = 3100;
function Y(z) = W - z;              // step-by-step z (from the left rail) to model y

C_PLY = [0.91, 0.81, 0.64]; C_CARPET = [0.42, 0.72, 0.38]; C_RAIL = [0.24, 0.24, 0.24];
C_CAP = [0.97, 0.97, 0.97]; C_BUN = [0.89, 0.70, 0.42]; C_SAUS = [0.75, 0.31, 0.23];
C_CART = [0.96, 0.94, 0.88]; C_TIMBER = [0.85, 0.72, 0.54]; C_PRINT = [0.29, 0.56, 0.85];
C_RIB = [0.86, 0.76, 0.58];

module box(x0, x1, y0, y1, z0, z1) translate([x0, y0, z0]) cube([x1 - x0, y1 - y0, z1 - z0]);

// ---------- deck modules ----------
module ribs(x0, len, cross) {
    color(C_RIB) {
        for (yy = [[0, 24], [294, 306], [594, 606], [876, 900]]) box(x0 + 24, x0 + len - 24, yy[0], yy[1], R0, R0 + 55);
        box(x0, x0 + 24, 0, W, R0, R0 + 55);
        box(x0 + len - 24, x0 + len, 0, W, R0, R0 + 55);
        for (c = cross) box(x0 + c - 6, x0 + c + 6, 24, W - 24, R0, R0 + 55);
    }
    color([0.15, 0.15, 0.15]) for (yy = [12, 300, 600, 888]) for (c = concat([12, len - 12], cross))
        translate([x0 + c - 25, yy - 12, 0]) cube([50, 25, R0]);   // EVA pads
}
module top(x0, len) color(C_PLY) box(x0, x0 + len, 0, W, R0 + 55, TOP);

// ---------- the assembled hole ----------
module rails() {
    color(C_RAIL) {
        box(0, LT, W, W + 12, R0, RTOP);
        box(0, LT, -12, 0, R0, RTOP);
        box(LT, LT + 12, -12, W + 12, R0, RTOP);
        box(-12, 0, -12, W + 12, R0, TOP);          // tee-end fascia
    }
    color(C_CAP) difference() {
        union() {
            box(0, LT, W, W + 60, RTOP, CTOP);
            box(0, LT, -60, 0, RTOP, CTOP);
            box(LT, LT + 60, -60, W + 60, RTOP, CTOP);
        }
        box(1610, 1659, W + 23, W + 61, RTOP - 1, CTOP + 1);    // cart notch, left
        box(1610, 1659, -61, -23, RTOP - 1, CTOP + 1);          // cart notch, right
        box(98, 147, W + 23, W + 61, RTOP - 1, CTOP + 1);       // sign post notch
    }
    color(C_CAP) box(0, 24, 0, W, TOP, TOP + 45);               // low tee rail
}

module carpet() color(C_CARPET) {
    box(24, L1, 0, W, TOP, SURF);
    translate([0, 0, TOP]) linear_extrude(SURF - TOP)
        polygon([[L1, 0], [KINK, Y(550)], [LT, Y(550)], [LT, Y(350)], [KINK, Y(350)], [L1, W]]);
}

module boards() color(C_BUN) translate([0, 0, TOP]) linear_extrude(104) {
    // left bank board and channel wall (play face on the funnel side, 24 thick behind it)
    polygon([[L1, W], [KINK, Y(350)], [LT, Y(350)], [LT, Y(350) + 24], [KINK + 6, Y(350) + 24], [L1 + 45, W]]);
    // right side, mirrored
    polygon([[L1, 0], [KINK, Y(550)], [LT, Y(550)], [LT, Y(550) - 24], [KINK + 6, Y(550) - 24], [L1 + 45, 0]]);
}

module lids() {
    yl = W - 350 * 60 / 660;
    color(C_BUN) translate([0, 0, RTOP]) linear_extrude(CTOP - RTOP) {
        polygon([[L1 + 60, W], [LT, W], [LT, Y(350)], [KINK, Y(350)], [L1 + 60, yl]]);
        polygon([[L1 + 60, 0], [LT, 0], [LT, Y(550)], [KINK, Y(550)], [L1 + 60, W - yl]]);
    }
    // mustard zigzag on each lid
    color([0.98, 0.80, 0.15]) for (side = [0, 1]) for (i = [0 : 6])
        translate([L1 + 400 + i * 120, side == 0 ? W - 120 : 120, CTOP]) rotate([0, 0, (i % 2 == 0 ? 35 : -35) + (side == 0 ? 0 : 180)])
            translate([-70, -6, 0]) cube([140, 12, 0.8]);
}

module cup_and_tees() {
    color([0.05, 0.05, 0.05]) translate([3410, Y(450), SURF - 0.5]) cylinder(r = 52, h = 0.8, $fn = 60);
    color([1, 1, 1]) translate([3410, Y(450), SURF - 0.6]) difference() { cylinder(r = 55, h = 0.8, $fn = 60); translate([0, 0, -1]) cylinder(r = 52, h = 3, $fn = 60); }
    color(C_PRINT) for (p = [[300, 450], [1100, 300]]) translate([p[0], Y(p[1]), SURF - 0.3]) cylinder(r = 35, h = 0.8, $fn = 48);
}

// the cart's face lies in the plane x 1597-1600; u runs across the face from its left edge, h up from its bottom edge
// t runs toward the tee: the face is t 0-3 (x 1600 down to 1597), paint and text sit at t 3 and beyond
module on_face(t) multmatrix([[0, 0, -1, 1600 - t], [-1, 0, 0, 969], [0, 1, 0, R0 + 72], [0, 0, 0, 1]]) children();
module cart() {
    color(C_CART) on_face(0) linear_extrude(3)
        polygon([[0, 120], [69, 120], [69, 0], [259, 0], [259, 120], [479, 120], [479, 0], [969, 0], [969, 120], [1038, 120], [1038, 650], [0, 650]]);
    color(C_BUN) on_face(0) linear_extrude(3) hull() { translate([120, 720]) circle(80); translate([918, 720]) circle(80); }
    color(C_SAUS) on_face(-1) linear_extrude(5.5) hull() { translate([40, 800]) circle(45); translate([998, 800]) circle(45); }
    color([0.75, 0.22, 0.17]) on_face(2.9) linear_extrude(1.2) translate([519, 470]) text("HOT DOGS", size = 110, font = "Liberation Sans:style=Bold", halign = "center");
    color([0.2, 0.2, 0.2]) on_face(2.9) linear_extrude(1.2) translate([519, 330]) text("RELISH THE MOMENT", size = 52, font = "Liberation Sans:style=Bold", halign = "center");
    color([0.98, 0.80, 0.15]) on_face(2.9) linear_extrude(1.2) translate([160, 200]) square([700, 18]);
    // 11:59 clock
    color([0.1, 0.1, 0.1]) on_face(2.9) linear_extrude(1.5) translate([930, 560]) circle(45, $fn = 48);
    color([1, 1, 1]) on_face(4.2) linear_extrude(1.5) translate([930, 560]) { rotate(3) translate([-2, 0]) square([4, 36]); rotate(1) translate([-3, 0]) square([6, 26]); }
    // frame strips behind the face, uprights, foot plates
    color(C_TIMBER) for (h = [192, 450, 677, 900]) box(1600, 1612, -69, 969, R0 + h, R0 + h + 45);
    color(C_TIMBER) { box(1612, 1657, W + 24, W + 69, R0, R0 + 970); box(1612, 1657, -69, -24, R0, R0 + 970); }
    color(C_RAIL) { box(1484, 1784, W + 12, W + 24, R0, R0 + 150); box(1484, 1784, -24, -12, R0, R0 + 150); }
}

module sign() {
    color(C_TIMBER) box(100, 145, W + 24, W + 69, R0, R0 + 1300);
    color(C_RAIL) box(0, 250, W + 12, W + 24, R0, R0 + 150);
    color(C_RAIL) box(122.5 - 220, 122.5 + 220, W + 69, W + 81, R0 + 850, R0 + 1167);
    color([1, 1, 1]) box(122.5 - 210, 122.5 + 210, W + 81, W + 82, R0 + 860, R0 + 1157);
    color([0.1, 0.1, 0.1]) translate([122.5 + 180, W + 82.5, R0 + 1060]) rotate([90, 0, 180]) linear_extrude(1)
        text("8  HOT DOG CART", size = 40, font = "Liberation Sans:style=Bold");
    color([0.1, 0.1, 0.1]) translate([122.5 + 180, W + 82.5, R0 + 960]) rotate([90, 0, 180]) linear_extrude(1)
        text("Relish the Moment  ·  par 2", size = 26, font = "Liberation Sans");
    color(C_PRINT) translate([122.5, W + 70, R0 + 1235]) rotate([90, 0, 0]) translate([0, 0, -6]) linear_extrude(6)
        offset(r = 14) square(68, center = true);
}

module hole() {
    top(0, L1); top(L1, L2);
    ribs(0, L1, [813, 1627]); ribs(L1, L2, [606]);
    rails(); carpet(); boards(); lids(); cup_and_tees(); cart(); sign();
}

// ---------- how a deck module is built (M1, top half lifted off) ----------
module deck_view() {
    ribs(0, L1, [813, 1627]);
    color(C_PLY) translate([0, 0, 0]) box(1220, L1, 0, W, R0 + 55, TOP);                  // half the top on
    color(C_RAIL) box(0, L1, -12, 0, R0, RTOP);                                            // one rail fixed
    color(C_CAP) box(0, L1, -60, 0, RTOP, CTOP);
    color([0.7, 0.1, 0.1]) for (x = [1270 : 200 : 2400]) for (yy = [18, 300, 600, 882])
        translate([x, yy, TOP]) cylinder(r = 7, h = 1, $fn = 12);                         // screws along the rib lines
}

if (view == "hole") hole();
if (view == "deck") deck_view();
