// Pilot hole 8 (Hot Dog Cart): 3D-printed jigs and course parts.
// Doc 23 (docs/23-pilot-hole.md) says what each part is for and how many to print.
// Sizes in mm. Made for OpenSCAD 2021.01 or later (free: openscad.org).
//
// Render one part to STL:
//   openscad -D 'part="tee_insert"' -o tee_insert.stl pilot-parts.scad
// Or run  python3 tools/make_pilot_prints.py  to render every part into pilot/print/stl/.
//
// Before printing, set these two to your own measurements:
carpet = 4.0;   // the carpet's thickness, measured with calipers on an offcut (tee inserts are this thick)
tol    = 0.3;   // clearance for parts that slip over plywood; raise to 0.4-0.5 if your printer prints tight
//
// Every part fits a 220 x 220 mm bed. PLA is fine for jigs; use PETG for parts on the course
// (rail boots, corner covers, tee inserts), because PLA softens in a hot lorry.

part = "tee_insert";
$fn = 72;
FONT = "Liberation Sans:style=Bold";

// ---------- shared numbers from doc 22's build standard ----------
PLY      = 12;     // plywood thickness
RUB      = 3;      // rubber strip under ribs and rails
RIB      = 55;     // standard rib height
RAIL_W   = 171;    // standard rail strip (top stands 100 above the carpet)
CAP_W    = 60;     // white cap width (flush inside, 48 overhang outside)
DOWEL_Z  = 150;    // dowel centre, measured in from the deck edge
DOWEL_D  = 10;     // hardwood dowel diameter

// ---------- 1. strip gauge (go / no-go) ----------
// Slide the strip's width into the slot: it must enter the wide mouth and stop at the step.
// Too wide: it won't go in. Too narrow: it slides past the step. Tolerance +/- 0.5 mm.
// Check the slots with calipers after printing and sand them to size if needed.
module strip_gauge(W) {
    B = W + 30; go = W + 0.5; nogo = W - 0.5;
    difference() {
        cube([B, 46, 6]);
        translate([(B - go) / 2, -1, -1])   cube([go, 16, 8]);
        translate([(B - nogo) / 2, -1, -1]) cube([nogo, 31, 8]);
        translate([B / 2, 38, 5]) linear_extrude(2)
            text(str(W, " ±0.5"), size = 6, font = FONT, halign = "center", valign = "center");
    }
}

// ---------- 2. dowel drill guide (print one "left" and one "right") ----------
// Stands on the floor, its face flat against the module's end ribs and its lip hooked round
// the OUTSIDE face of the side rail. The hole is then 150 in from the deck edge and halfway up
// the 55 mm end rib, on every module, so any module joins any other.
// Drill 10 mm through the guide and 22 mm into the rib: put a tape flag on the bit at 57 mm.
module dowel_guide(mirror_it = false) {
    off = DOWEL_Z + PLY;          // 162 from the rail's outside face to the hole
    hy  = RUB + RIB / 2;          // 30.5 above the floor
    L = off + 22; H = 58; T = 35; F = 6;
    module body() difference() {
        union() {
            cube([L, T, 5]);                                  // foot on the floor
            cube([L, F, H]);                                  // face plate against the end ribs
            translate([off - 15, 0, 0]) cube([30, T, H]);     // drill boss: a 35 mm long guide hole
            for (x = [40, 100]) translate([x, 0, 0])          // gussets
                rotate([90, 0, 90]) linear_extrude(5) polygon([[0, 0], [T, 0], [0, H]]);
            translate([-F, -20, 0]) cube([F, 20 + T, H]);     // lip round the rail's outside face
        }
        translate([off, -1, hy]) rotate([-90, 0, 0]) cylinder(d = DOWEL_D + 0.4, h = T + 2);
        translate([off, T - 0.6, hy]) rotate([-90, 0, 0]) cylinder(d1 = DOWEL_D + 0.4, d2 = DOWEL_D + 3, h = 1);
    }
    mirror([mirror_it ? 1 : 0, 0, 0]) body();
    // label on the foot, never mirrored
    translate([mirror_it ? -70 : 70, 22, 5]) linear_extrude(1.2)
        text(mirror_it ? "R" : "L", size = 12, font = FONT, halign = "center", valign = "center");
}

// ---------- 3. mitre check square ----------
// A small square with a fence: hook the fence on the board's edge; the long edge is at
// `a` degrees off square. 14 for hole 8's bank boards; 22.5 and 45 for holes 5 and 2.
module mitre_square(a = 14) {
    L = 110; F = 8;
    difference() {
        union() {
            // the bottom edge leaves the fence at `a` degrees off square
            linear_extrude(4) polygon([[F, 0], [F + L, L * tan(a)], [F + 18, L * tan(a) + 70], [F, L * tan(a) + 70]]);
            cube([F, L * tan(a) + 70, 12]);                   // fence: hook it on the board's edge
        }
        translate([F + 22, L * tan(a) + 30, 3]) linear_extrude(2) text(str(a, "°"), size = 13, font = FONT);
    }
}

// ---------- 4. DIY Stimp ramp ----------
// A 20 degree V-groove. Put the ball uphill of a card in the slot, pull the card straight up.
// Every release is the same, so roll-outs compare surfaces and holes (doc 23, test 6).
module stimp_ramp() {
    L = 220; W = 64; ang = 20; depth = 19;
    difference() {
        // wedge body
        hull() {
            cube([L, W, 0.8]);
            translate([L - 8, 0, 0]) cube([8, W, L * tan(ang)]);
        }
        // V-groove along the slope (90 degree included angle)
        translate([0, W / 2, 0]) rotate([0, -ang, 0])
            translate([-20, 0, -depth]) rotate([45, 0, 0])
                cube([L + 60, 40, 40]);
        // card slot across the groove, 180 along the slope from the exit
        translate([180 * cos(ang), 0, 180 * sin(ang)]) rotate([0, -ang, 0])
            translate([-0.75, W / 2 - 25, -depth - 5]) cube([1.5, 50, 60]);
        translate([60, 4, 1]) rotate([90, 0, 0]) linear_extrude(5)
            text("STIMP 20°", size = 8, font = FONT);
    }
}

// ---------- 5. cup depth gauge: bridge and rod ----------
// Lay the bridge on the carpet across the cup and drop the rod through it onto the foam.
// The bridge's top face must sit between the two rings on the rod: depth 60-68 (doc 13 s5.3).
module cup_bridge() {
    difference() {
        translate([-85, -12, 0]) cube([170, 24, 10]);
        translate([0, 0, -1]) cylinder(d = 10.4, h = 12);
        translate([-70, 0, 9]) linear_extrude(2) text("CUP 60-68", size = 6, font = FONT, valign = "center");
    }
}
module cup_rod() {
    // printed lying down, with a flat underneath; rings at 70 and 78 from the tip
    // (bridge 10 thick + depth 60 and 68)
    difference() {
        union() {
            rotate([0, 90, 0]) cylinder(d = 9.6, h = 110);
            translate([110, -10, -4.8]) cube([16, 20, 9.6]);    // grip
        }
        translate([-1, -6, -10.6]) cube([130, 12, 6]);           // flat underneath
        for (x = [70, 78]) translate([x - 0.5, -6, 3.6]) cube([1, 12, 2]);  // rings (top grooves)
    }
}

// ---------- 6. tee insert and its knife ring ----------
// Knife-cut a 70 mm hole in the carpet using the ring, lift out the disc, glue the insert to
// the plywood. It sits flush with the carpet; the dimple shows where to put the ball.
module tee_insert(junior = false) {
    difference() {
        cylinder(d = 70, h = carpet);
        translate([0, 0, carpet - 0.8]) difference() {          // top chamfer
            cylinder(d = 72, h = 1);
            cylinder(d1 = 70 - 1.6, d2 = 70 - 1.6 + 2, h = 1);
        }
        translate([0, 0, carpet + 26 - 1.2]) sphere(r = 26);  // shallow dimple, about 1.2 deep
        if (junior) translate([0, -24, carpet - 0.6]) linear_extrude(1)
            text("J", size = 9, font = FONT, halign = "center", valign = "center");
    }
}
module tee_knife_ring() {
    difference() {
        union() {
            cylinder(d = 100, h = 5);
            for (a = [0, 180]) rotate(a) translate([45, -10, 0]) cube([25, 20, 5]);
        }
        translate([0, 0, -1]) cylinder(d = 70.6, h = 7);
    }
}

// ---------- 7. rail end boot ----------
// Slips over the end of a rail and its cap where the rail stops (the tee end of every hole).
// Covers the end grain, rounds the corner, and stays 60+ mm above the carpet, clear of the ball.
module rail_end_boot(h = 40) {
    t = 2.2; D = 22;
    difference() {
        union() {
            hull() for (u = [-t + 2, CAP_W + t - 2]) for (y = [-2, PLY + t - 2]) for (x = [0, D + t - 2])
                translate([u, y, x]) sphere(r = 2, $fn = 16);
            hull() for (u = [-t + 2, PLY + t - 2]) for (y = [-h, 0]) for (x = [0, D + t - 2])
                translate([u, y, x]) sphere(r = 2, $fn = 16);
        }
        // cavity, open at the bottom and toward the rail (x < D)
        translate([-tol, -tol, -5]) cube([CAP_W + 2 * tol, PLY + 2 * tol, D + 5]);
        translate([-tol, -h - 5, -5]) cube([PLY + 2 * tol, h + 5 + tol, D + 5]);
        translate([-10, -h - 20, -20]) cube([CAP_W + 20, h + 40, 20]);   // flat print face
    }
}

// ---------- 8. corner cover ----------
// Sits on the caps at a far-end outside corner and hides the butt joint between the side cap
// and the end cap. Glue it with construction adhesive and pin it. Printed upside down (as
// modelled: plate on the bed, lips up). Outer corner R 8; inside it the lips stay square,
// so the plywood caps need no rounding first.
module corner_cover() {
    A = 110; t = 2.4; lip = PLY + 2; R = 8;
    module outer() offset(r = R) offset(delta = -R) union() {
        square([A, CAP_W + t]);
        square([CAP_W + t, A]);
    }
    linear_extrude(t) outer();
    linear_extrude(lip + t) difference() {
        outer();
        translate([t, t]) union() { square([A + 5, CAP_W + 5]); square([CAP_W + 5, A + 5]); }
    }
}

// ---------- 9. "11:59" clock (one per hole: the find-the-11:59 game) ----------
// Print the base in black and change to white at 3 mm for the rim, ticks and hands.
module clock_1159() {
    D = 90; b = 3;
    difference() {
        union() {
            cylinder(d = D, h = b);
            translate([0, 0, b]) difference() { cylinder(d = D, h = 1.6); translate([0, 0, -1]) cylinder(d = D - 4, h = 4); }
            for (i = [0 : 11]) rotate(-i * 30) translate([-1.2, D / 2 - 11, b]) cube([2.4, i % 3 == 0 ? 8 : 5, 1.2]);
            translate([0, 0, b]) cylinder(d = 8, h = 2);
            rotate(-359.5) translate([-2.5, 0, b]) cube([5, 24, 1.6]);      // hour hand, a hair before 12
            rotate(-354)   translate([-1.5, 0, b]) cube([3, 34, 1.8]);      // minute hand at 59
        }
        for (x = [-30, 30]) translate([x, -18, -1]) { cylinder(d = 4, h = 10); translate([0, 0, b - 1.2]) cylinder(d1 = 4, d2 = 8, h = 2.2); }
    }
}

// ---------- 10. hole-number badge (rounded square, not a circle or a diamond) ----------
// A coloured circle with a number is close to the subway's licensed line symbols, and the
// subway also uses diamonds for express trains (doc 13 s5.8), so this is a rounded square.
module number_badge(n = 8) {
    S = 96; r = 14; b = 3;
    difference() {
        union() {
            linear_extrude(b) offset(r = r) square(S - 2 * r, center = true);
            translate([0, 0, b]) linear_extrude(1.5) difference() {
                offset(r = r) square(S - 2 * r, center = true);
                offset(r = r - 3) square(S - 2 * r - 0.01, center = true);
            }
            translate([0, 2, b]) linear_extrude(2.2)
                text(str(n), size = n >= 10 ? 44 : 54, font = FONT, halign = "center", valign = "center");
        }
        for (y = [-38, 38]) translate([0, y, -1]) { cylinder(d = 4, h = 10); translate([0, 0, b - 1.2]) cylinder(d1 = 4, d2 = 8, h = 2.2); }
    }
}

// ---------- 11. squeeze bottle for the cart (decor, print in "vase mode") ----------
// Slicer: spiral / vase mode, one wall. Print one in yellow (mustard) and one in red (ketchup).
// Screw it to the cart's shelf through a plywood disc glued inside the base.
module squeeze_bottle() {
    rotate_extrude($fn = 96) polygon([
        [0, 0], [34, 0], [36, 4], [36, 120], [33, 132], [24, 142], [14, 146],
        [14, 152], [10, 156], [6, 180], [3, 196], [0, 196]
    ]);
}

// ---------- which part to render ----------
if (part == "strip_gauge_45")  strip_gauge(45);
if (part == "strip_gauge_55")  strip_gauge(55);
if (part == "strip_gauge_60")  strip_gauge(60);
if (part == "strip_gauge_104") strip_gauge(104);
if (part == "strip_gauge_171") strip_gauge(171);
if (part == "dowel_guide_L")   dowel_guide(false);
if (part == "dowel_guide_R")   dowel_guide(true);
if (part == "mitre_square_14") mitre_square(14);
if (part == "stimp_ramp")      stimp_ramp();
if (part == "cup_bridge")      cup_bridge();
if (part == "cup_rod")         cup_rod();
if (part == "tee_insert")      tee_insert(false);
if (part == "tee_insert_J")    tee_insert(true);
if (part == "tee_knife_ring")  tee_knife_ring();
if (part == "rail_end_boot")   mirror([0, 0, 1]) rail_end_boot(40);   // end wall on the bed
if (part == "corner_cover")    corner_cover();
if (part == "clock_1159")      clock_1159();
if (part == "number_badge_8")  number_badge(8);
if (part == "squeeze_bottle")  squeeze_bottle();
