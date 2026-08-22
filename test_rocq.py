from pytanque import Pytanque

# Connect to the Petanque TCP server
pet = Pytanque("localhost", 8765)
pet.connect()

# Set workspace to your examples directory
pet.set_workspace(False, "/home/john-varghese/dev/repos/nlir/examples")

# File and theorem to prove
file_path = "/home/john-varghese/dev/repos/nlir/examples/foo.v"
theorem_name = "foo"

# Start proof, get initial state
state = pet.start(file_path, theorem_name)
print("Initial goals:", pet.goals(state))

# Apply tactics step by step
state = pet.run(state, "intros.")
print("After intros:", pet.goals(state))

state = pet.run(state, "lia.")
print("After lia:", pet.goals(state))

# Close connection
pet.close()
