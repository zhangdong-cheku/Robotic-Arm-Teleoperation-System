// ============================================================================
// Robotic-Arm-Teleoperation-System — Leader-Arm & 22mm E-STOP Desktop Dock
// Provides a weighted ergonomic desk base for ELO + industrial emergency stop
// ============================================================================

$fn = 64;

deck_w      = 210.0;
deck_d      = 130.0;
deck_h      = 16.0;
estop_bore  = 22.3;   // Standard 22 mm mushroom E-STOP panel cutout
elo_pcd     = 64.0;   // 4x M4 mounting pattern for leader arm base
m4_hole     = 4.3;

difference() {
    cube([deck_w, deck_d, deck_h]);

    // 22 mm E-STOP switch cutout (right bay)
    translate([deck_w - 42, deck_d / 2, -1])
        cylinder(h = deck_h + 2, d = estop_bore);

    // Leader-arm mounting bolt circle (left bay)
    for (i = [0 : 3]) {
        a = 45 + i * 90;
        translate([68 + (elo_pcd / 2) * cos(a), deck_d / 2 + (elo_pcd / 2) * sin(a), -1])
            cylinder(h = deck_h + 2, d = m4_hole);
    }

    // Rear USB-C cable strain-relief channel
    translate([58, deck_d - 16, -1]) cube([20, 18, 8]);
}
