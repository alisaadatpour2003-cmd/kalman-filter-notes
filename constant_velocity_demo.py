"""Estimate position and velocity using synthetic position readings."""
from random import Random


def main():
    random = Random(7)
    dt = 0.1
    position = velocity = 0.0
    p00 = p11 = 1.0
    p01 = 0.0
    for sample in range(1, 101):
        measured = 1.5 * dt * sample + random.gauss(0.0, 0.4)
        prediction = position + dt * velocity
        a = p00 + 2 * dt * p01 + dt * dt * p11 + 0.001
        b = p01 + dt * p11
        c = p11 + 0.01
        innovation_variance = a + 0.16
        error = measured - prediction
        position = prediction + (a / innovation_variance) * error
        velocity += (b / innovation_variance) * error
        p00 = a - a * a / innovation_variance
        p01 = b - a * b / innovation_variance
        p11 = c - b * b / innovation_variance
    print(f"Final position: {position:.2f} m, velocity: {velocity:.2f} m/s")


if __name__ == "__main__":
    main()
