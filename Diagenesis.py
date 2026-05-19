import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import numpy as np

dt = 1                     # timestep (years)
tmax = 1500                # total simulation time (years)
nsteps = int(tmax / dt)

sedimentation_rate = 0.01  # cm/year
mixed_layer_depth = 10     # cm
sigma = 0.4                # standard deviation of jump size (cm)
#above 10 cm: stochastic transport
#below 10 cm: burial dominated
new_particles_per_step = 3
particle_depths = []
particle_ages = []
saved_depths = []

for step in range(nsteps):
    for j in range(new_particles_per_step):

        particle_depths.append(0.0)
        particle_ages.append(0.0)
    for i in range(len(particle_depths)):

        # Burial
        burial_distance = sedimentation_rate * dt

        particle_depths[i] += burial_distance

        # Bioturbation inside mixed layer
        if particle_depths[i] <= mixed_layer_depth:

            jump = np.random.normal(loc=0, scale=sigma)

            # Limit extreme jumps
            jump = np.clip(jump, -2, 2)

            particle_depths[i] += jump

            # Enforce sediment-water interface boundary
            if particle_depths[i] < 0:

                particle_depths[i] = 0

        # Update age
        particle_ages[i] += dt

    if step % 50 == 0:

        saved_depths.append(particle_depths.copy())

# PLOT: Evolution of sedminet mixing through time

plt.figure(figsize=(9, 8), dpi=300)

# Select only a few representative timesteps
selected_indices = np.linspace(
    0,
    len(saved_depths) - 1,
    6,
    dtype=int
)

for idx in selected_indices:

    depths = saved_depths[idx]

    hist, bins = np.histogram(depths, bins=35)

    bin_centers = 0.5 * (bins[:-1] + bins[1:])

    plt.plot(
        hist,
        bin_centers,
        linewidth=2,
        alpha=0.85,
        label=f'{idx * 500} yr'
    )

# Depth increases downward
plt.gca().invert_yaxis()

# Labels
plt.xlabel("Particle Abundance", fontsize=8)
plt.ylabel("Sediment Depth (cm)", fontsize=8)

# Title
plt.title(
    "Development of the Bioturbated Mixed Layer Through Time",
    fontsize=7,
    pad=7
)

# Improve readability
plt.xticks(fontsize=5)
plt.yticks(fontsize=5)

# Smaller cleaner legend
plt.legend(
    title="Model Time",
    fontsize=3,
    title_fontsize=3,
    loc='lower right'
)

# Light grid for readability
plt.grid(alpha=0.2)

# Prevent clipping
plt.tight_layout()

plt.show()

#Particle depth with age coloring

plt.figure(figsize=(7, 8), dpi=300)

plt.scatter(
    particle_ages,
    particle_depths,
    s=4,
    alpha=0.5
)

plt.gca().invert_yaxis()

plt.xlabel("Particle Age (years)", fontsize=7)
plt.ylabel("Sediment Depth (cm)", fontsize=7)

plt.title(
    "Age Structure of Bioturbated Sediment",
    fontsize=8,
    pad=8
)

plt.xticks(fontsize=6)
plt.yticks(fontsize=6)

plt.tight_layout()

plt.show()

#This model is intended as a conceptual stochastic transport prototype
# rather than a fully parameterized sediment reaction-transport model.
