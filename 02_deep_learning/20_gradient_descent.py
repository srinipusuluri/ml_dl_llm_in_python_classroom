# Lesson 20: Gradient descent
# Section: 02 · Deep learning
# Run it:  python 20_gradient_descent.py
# Or open the notebook in Google Colab (see the README).

# Minimize f(w) = (w - 3)^2 ; gradient = 2(w - 3)
# Start from a bad guess, then repeatedly step downhill
w = 0.0
# Learning rate = step size (too big overshoots, too small is slow)
lr = 0.1
# Each step: measure the slope (gradient), then move against it
for step in range(1, 21):
    grad = 2 * (w - 3)
    # Update rule: new w = old w - learning_rate * gradient
    w = w - lr * grad
    # Print a few checkpoints; w converges to 3
    if step in (1, 2, 5, 10, 20):
        print(f"step {step:2}: w={w:.4f}  loss={(w-3)**2:.5f}")
