
from mpi4py import MPI
import random

# Initialize MPI communication
comm = MPI.COMM_WORLD

# Get the ID of this process and total number of processes
rank = comm.Get_rank()
size = comm.Get_size()


def estimate_pi(total_points):
    # Process 0 distributes the work among all processes
    if rank == 0:
        base = total_points // size
        remainder = total_points % size

        # Distribute points equally, accounting for any remainder
        point_counts = [
            base + (1 if i < remainder else 0)
            for i in range(size)
        ]
    else:
        point_counts = None

    # Scatter distributes the workload to every process
    local_points = comm.scatter(point_counts, root=0)

    # Each process generates its own random points
    rng = random.Random(42 + rank)

    local_inside = 0

    for _ in range(local_points):
        x = rng.random()
        y = rng.random()

        # Check whether the point falls inside the quarter-circle
        if (x * x + y * y) <= 1:
            local_inside += 1

    # Reduce combines the results from all processes
    total_inside = comm.reduce(
        local_inside,
        op=MPI.SUM,
        root=0
    )

    return total_inside


def main():
    total_points = 10_000_000

    # Synchronize processes before starting the timer
    comm.Barrier()
    start_time = MPI.Wtime()

    inside = estimate_pi(total_points)

    # Synchronize before measuring completion time
    comm.Barrier()
    elapsed = MPI.Wtime() - start_time

    # Get the slowest process's elapsed time
    max_elapsed = comm.reduce(
        elapsed,
        op=MPI.MAX,
        root=0
    )

    # Only process 0 displays the final result
    if rank == 0:
        pi_estimate = 4 * inside / total_points

        print("\n===== MPI MONTE CARLO PI ESTIMATOR =====")
        print(f"Total processes : {size}")
        print(f"Total points    : {total_points:,}")
        print(f"Points inside   : {inside:,}")
        print(f"Estimated PI    : {pi_estimate:.10f}")
        print(f"Execution time  : {max_elapsed:.4f} seconds")
        print("========================================")


if __name__ == "__main__":
    main()
