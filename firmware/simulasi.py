from pid import PID

pid = PID(kp=1.2, ki=2.0, kd=0.01, dt=0.1)
speed = 0.0
for step in range(50):
    output = pid.update(50.0, speed)
    speed += (output - speed) * 0.1 / 0.5
    if step % 5 == 0:
        print(f"t={step * 0.1:.1f}s output={output:.1f} speed={speed:.1f}")
