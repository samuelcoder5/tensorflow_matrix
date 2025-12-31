import tensorflow as tf

x = tf.constant([[1,2,3],[0,1,1]])
y = tf.constant([[2,3,4],[0,1,0]])

with tf.Session() as sess:
  
  res = sess.run(tf.matmul(x,y))

print(res)
