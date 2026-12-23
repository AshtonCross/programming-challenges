
(defparameter *values* nil)

(let ((input (open "../inputp1.txt" :if-does-not-exist nil)))
  (when input
    (loop for line = (read-line input nil)
	  while line do (if (assoc (parse-integer line) *values*)
			    (incf (cdr (assoc (parse-integer line) *values*)))
			    (setq *values* (append (list (cons (parse-integer line) 1)) *values*))))))

(defparameter *bottom-3* (subseq
	       (sort *values* #'< :key #'cdr)
	       0 3))

(let ((product 1))
  (loop for id in *bottom-3*
	do (setq product (* product (car id))))
  (format t "~a~%" product))
      
