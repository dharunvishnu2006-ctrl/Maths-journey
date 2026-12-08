
def asteroid_collision(asteroids):
    stack = []

    for a in asteroids:
        alive = True

        while stack and a < 0 and stack[-1] > 0:
            if stack[-1] < abs(a):
                stack.pop()

            elif stack[-1] == abs(a):
                stack.pop()
                alive = False
                break

            else:
                alive = False
                break

        if alive:
            stack.append(a)

    return stack


# Main test cases
print(asteroid_collision([6, 9, -4]))
print(asteroid_collision([7, -7]))
print(asteroid_collision([8, 3, -5]))
print(asteroid_collision([3, -8, 2, -6, 5]))

# Edge cases
print(asteroid_collision([]))
print(asteroid_collision([5, 10, 15]))
print(asteroid_collision([-5, -10, -15]))
print(asteroid_collision([10, -5]))
print(asteroid_collision([5, -10]))
print(asteroid_collision([5, -5]))
print(asteroid_collision([10, 2, -5]))
