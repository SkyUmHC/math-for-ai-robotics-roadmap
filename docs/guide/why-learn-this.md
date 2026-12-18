# Why learn this mathematics

Modern AI and robotics systems are built from a few mathematical objects: vectors and matrices that hold data and model weights, derivatives that tell a model how to improve, probabilities that describe uncertainty, equations that describe how a system changes over time, and rotations and waves that describe motion and signals. A person who knows these can predict what a system will do, find out why it fails, and judge claims about new methods. A person who knows only the tool names cannot. The table below says why each block matters and where it appears in the real world; each week then repeats this for its own subject.

| Block (weeks) | Why it matters | Where it is used in the real world |
|---|---|---|
| Foundations (1) | Logs, number bases, and complex numbers are the vocabulary of every later week | A language model scores a sentence as a sum of logs; chips store numbers in binary; rotations and waves use complex numbers |
| Linear algebra (2-3) | Data and model weights are vectors and matrices; the cost and the stability of a computation follow from their structure | Search by similarity, attention, compressing a model by low rank, fitting a line to noisy data |
| Calculus and numerical error (4-6) | Training is moving downhill on a function, and a computer only approximates every function it evaluates | Backpropagation, activation functions, avoiding overflow in softmax, low-bit weights |
| Differential and difference equations (7) | Anything that updates itself is such an equation, and eigenvalues decide whether it stays stable | Robot control loops, physics simulation, recurrent and state-space layers |
| Probability, statistics, information (8-10) | Uncertainty can be computed, and a training loss is a likelihood | Sampling the next word, sensor noise, loss functions, perplexity, distillation |
| Optimization, estimation, decisions (11-13) | Training is optimization; tracking is estimation; choosing actions is decision theory | Gradient descent and Adam, tracking with noisy sensors (Kalman filter), reinforcement learning |
| Discrete mathematics (14-15) | Databases, memory, and chips are finite and exact, and counting tells how much work or storage is needed | Database joins, cache size, integer ranges for quantized weights, logic circuits, matching tasks to robots |
| Geometry and Fourier (16-18) | Robots and cameras describe motion by rotations, and signals are sums of waves | Robot arms, graphics and cameras, audio and sensor filtering, fast convolution with the FFT |
