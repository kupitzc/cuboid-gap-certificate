; T1 B2. Sufficient for D < 4 A^2 under the size hypothesis.
; A counterexample would satisfy these constraints. Expect unsat.
(set-logic QF_NRA)
(define-fun sq ((z Real)) Real (* z z))
(declare-const u Real)
(declare-const x Real)
(define-fun c4 () Real (/ 80 287))
(assert (>= u 7))
(assert (and (> x 0) (< x 1) (>= (* x u u) (* 4 (+ u 1)))))
(assert (>= (sq (sq (+ 1 x)))
            (* 4 c4 (sq (* x x x)) (sq (sq (sq u))))))
(check-sat)
