// Millimetres. Fit study only. +Y faces rear. Render one part at a time.
part = "assembly";
$fn = 120;
radius = 140;
wall = 3;
width = 162;
depth = 174;
height = 110;
front = -106;
gap = 1.5;
body_h = 240;
assert(sqrt(pow(width/2,2)+pow(max(abs(front), abs(front+depth)),2)) < radius-wall);
module bin() {
    difference() {
        cube([width,depth,height]);
        translate([wall,wall,wall]) cube([width-2*wall,depth-2*wall,height]);
        translate([width/2,wall+1,height-22]) rotate([90,0,0]) cylinder(r=13,h=wall+2);
    }
}
module sleeve() {
    difference() {
        cylinder(r=radius,h=body_h);
        translate([0,0,wall]) cylinder(r=radius-wall,h=body_h);
        translate([-width/2-gap,-radius-1,wall])
            cube([width+2*gap,radius+1,height+gap]);
    }
}
module dome() {
    difference() {
        sphere(radius);
        sphere(radius-wall);
        translate([-radius-1,-radius-1,-radius-1]) cube([2*radius+2,2*radius+2,radius+1]);
        // Front and rear camera sight holes
        translate([0,-radius-1,54]) rotate([-90,0,0]) cylinder(r=12,h=2*radius+2);
        // Future lidar cable passage
        cylinder(r=10,h=radius+1);
    }
}
if (part=="bin") bin();
if (part=="sleeve") sleeve();
if (part=="dome") dome();
if (part=="assembly") {
    color("white") sleeve();
    color("royalblue") translate([-width/2,front,wall]) bin();
    color("silver") translate([0,0,body_h]) dome();
}
