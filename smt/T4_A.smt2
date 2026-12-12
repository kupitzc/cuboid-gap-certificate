; T4 step 1. Separate the fourth powers of the two square roots.
; A counterexample would satisfy these constraints. Expect unsat.
(set-logic QF_NRA)
(define-fun sq ((z Real)) Real (* z z))
(declare-const mu Real)
(declare-const mv Real)
(assert (and (>= mu 1) (>= mv (+ mu 2))))
(assert (<= (- (sq (sq mv)) (sq (sq mu))) (* 8 mu mu mu)))
(check-sat)
