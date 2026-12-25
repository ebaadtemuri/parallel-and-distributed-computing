
# Chapter 4 - Parallel Monte Carlo Pi Estimator

## Overview

This project implements the Monte Carlo method to estimate the value of Pi (π) using parallel computing with Python and MPI.

The workload is distributed among multiple processes. Each process generates random points, calculates how many fall inside a quarter-circle, and communicates its result to the root process.

The root process combines the results to calculate the final approximation of Pi.

## Concepts Used

- MPI (Message Passing Interface)
- Process identification using Get_rank()
- Process count using Get_size()
- Scatter for distributing workloads
- Reduce for combining results
- MPI Barrier for process synchronization
- MPI.Wtime() for execution time measurement

## Requirements

- Python 3.12+
- Microsoft MPI
- mpi4py

Install mpi4py:

    py -m pip install mpi4py

## How to Run

Navigate to the project root directory.

Run with 1 process:

    mpiexec -n 1 py my_usecases/chapter04_mpi_pi_estimator/pi_estimator.py

Run with 2 processes:

    mpiexec -n 2 py my_usecases/chapter04_mpi_pi_estimator/pi_estimator.py

Run with 4 processes:

    mpiexec -n 4 py my_usecases/chapter04_mpi_pi_estimator/pi_estimator.py

## Performance Comparison

The program uses 10 million random points.

| Number of Processes | Execution Time |
|---------------------|----------------|
| 1                   | 3.4389 seconds |
| 2                   | 1.2814 seconds |
| 4                   | 0.7529 seconds |

## Mathematical Formula

Pi is estimated using:

Pi = 4 × (Points inside quarter-circle / Total points)

## Author

[ebaadtemuri]
