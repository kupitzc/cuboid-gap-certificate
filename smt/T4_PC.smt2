; T4 step 2. Bound (P C)^2 with W = w^2.
; A counterexample would satisfy these constraints. Expect unsat.
(set-logic QF_NRA)
(define-fun sq ((z Real)) Real (* z z))
(declare-const A Real)
(declare-const B Real)
(declare-const W Real)
(assert (and (> A 0) (> B 0) (> W (* 2 A)) (< (* A W) (sq B))))
(assert (>= (* 4 A A A (sq B) W (sq (+ W A)))
            (* 9 (sq (sq (sq B))))))
(check-sat)
