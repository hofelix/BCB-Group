import trimesh

# Load all the meshes
meshes = []
mesh_paths = ['C:/Users/USER/Desktop/Yang/0.3-2-3.obj', 'C:/Users/USER/Desktop/Yang/0.5-1-10.obj', 'C:/Users/USER/Desktop/Yang/1.obj', 'C:/Users/USER/Desktop/Yang/2.obj']
for mesh_path in mesh_paths:
    mesh = trimesh.load(mesh_path)
    meshes.append(mesh)

# Find the intersection of all meshes
intersection = trimesh.boolean.intersection(meshes)

# Calculate the volume of intersection and the individual meshes
intersection_volume = intersection.volume
mesh_volumes = [mesh.volume for mesh in meshes]

# Calculate the overlap percentage
overlap_percentage = (intersection_volume / sum(mesh_volumes)) * 100
print('Overlap Percentage:', overlap_percentage)
