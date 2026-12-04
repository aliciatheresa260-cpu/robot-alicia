class PID:
    def __init__(self, kp, ki=0.0, kd=0.0, dt=0.1, limit=100.0):
        self.kp, self.ki, self.kd, self.dt = kp, ki, kd, dt
        self.limit = limit
        self.integral = 0.0
        self.prev_error = None

    def update(self, setpoint, measurement):
        error = setpoint - measurement
        self.integral += error * self.dt
        derivative = 0.0
        if self.prev_error is not None:
            derivative = (error - self.prev_error) / self.dt
        self.prev_error = error
        output = (self.kp * error + self.ki * self.integral
                + self.kd * derivative)
        # anti-windup: batalkan integrasi saat keluaran jenuh
        if abs(output) > self.limit and output * error > 0:
            self.integral -= error * self.dt
        return max(-self.limit, min(self.limit, output))
