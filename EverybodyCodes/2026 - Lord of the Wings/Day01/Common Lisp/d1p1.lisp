;; This is not ideal. Rewrite later? (probably not)

(require :asdf)

(defparameter *file* (open "../INPUT.txt" :direction :input))
(defparameter *input* (read-line *file*))
(close *file*)

(setf *input* (mapcar #'parse-integer
	(uiop:split-string *input*
			   :separator '(#\,))))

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

