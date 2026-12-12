; T1b B1. Sufficient for k < w under the size hypothesis.
; A counterexample would satisfy these constraints. Expect unsat.
(set-logic QF_NRA)
(define-fun sq ((z Real)) Real (* z z))
(declare-const u Real)
(declare-const x Real)
(define-fun c4 () Real (/ 289 10000))
(assert (>= u 5001))
(assert (and (> x 0) (< x 1) (>= (* x u u) (* 4 (+ u 1)))))
(assert (>= (* (+ 1 x) (sq (+ 1 x (* x x))))
            (* c4 (sq x) (sq (sq u)))))
(check-sat)
