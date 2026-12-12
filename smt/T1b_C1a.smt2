; T1b C1a. Exclude x >= 3/250 using X <= P C.
; A counterexample would satisfy these constraints. Expect unsat.
(set-logic QF_NRA)
(define-fun sq ((z Real)) Real (* z z))
(declare-const x Real)
(define-fun c4 () Real (/ 289 10000))
(assert (and (>= x (/ 3 250)) (< x 1)))
(assert (<= (* c4 x x x (sq 5001))
            (* (sq (+ 1 x)) (sq (+ 1 x (* x x))))))
(check-sat)
