
;; temp: will draw from actual input file later
(defparameter *input* '(1 2 3 4 5 6 7 8 9 10 11 12 14 15 20 21 28 30 32 34 36 38 40 41 43 50 55 58 59 60 63 64 65 66 67 70 71 76 77 78 80 81 84 86 90 94 95 96 97 100 174 181 222 233 271 275 301 334 335 375 381 395 413 441 457 462 472 479 491 492 528 564 580 609 610 663 664 687 692 701 704 707 728 735 773 791 800 826 827 835 840 872 883 886 927 954 957 968 979 988))

(defparameter *output* nil)

(defun fixcones (coneslist)
  (let* ((cones (car coneslist))
	 (nearestsquare (ceiling (sqrt cones)))
	 (difference (- (* nearestsquare nearestsquare) cones))
	 (remaining (cdr coneslist)))
    (if remaining
	(cons difference (fixcones remaining))
	(cons difference nil))))


(setf *output* (fixcones *input*)) 
(print *output*)

;; i forgot to actually add the numbers so i do that here now i
;; guess... I should probably refactor

(defun sum (in-list)
  (if in-list
      (+ (car in-list) (sum (cdr in-list)))
      0))

(print (sum *output*))

