; T1b C1b. Bound the scaled positive part of Eq. (2).
; A counterexample would satisfy these constraints. Expect unsat.
(set-logic QF_NRA)
(define-fun sq ((z Real)) Real (* z z))
(declare-const x Real)
(declare-const q Real)
(define-fun c4 () Real (/ 289 10000))
(assert (and (> x 0) (< x (/ 3 250)) (> q 0) (< q 1)))
(define-fun F () Real
  (+ (* 8 (sq (- 1 q)) (sq (+ 1 x)) (+ 1 x))
     (* 4 (- 1 q) (sq (+ 1 x)) (sq x))))
(assert (>= F (* 287 c4)))
(check-sat)
