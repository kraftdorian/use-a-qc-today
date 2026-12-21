OPENQASM 3.0;
include "stdgates.inc";

qubit[3] q;
bit[3] c;
h q[1];
cx q[1], q[2];
cx q[1], q[0];
id q[2];
id q[0];
id q[1];
rz(2 * pi) q[2];
h q[2];
h q[0];
h q[1];
barrier q[0], q[1], q[2];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
