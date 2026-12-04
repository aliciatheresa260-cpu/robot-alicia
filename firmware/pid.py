class PID:
    def __init__(self, kp, ki=0.0, kd=0.0, dt=0.1):
        self.kp, self.ki, self.kd, self.dt = kp, ki, kd, dt
        self.integral = 0.0
        self.prev_error = None

    def update(self, setpoint, measurement):
        error = setpoint - measurement
        self.integral += error * self.dt
        derivative = 0.0
        if self.prev_error is not None:
            derivative = (error - self.prev_error) / self.dt
        self.prev_error = error
        return (self.kp * error + self.ki * self.integral
                + self.kd * derivative)
