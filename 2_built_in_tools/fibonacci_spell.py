#!/usr/bin/env python3
"""
🧙‍♂️ The Fibonacci Sequence Spell 🧙‍♂️
A magical incantation to reveal the sacred numbers of Leonardo Fibonacci

Each number is the sum of the two preceding ones,
A pattern found in nature's spirals and golden runs.
"""

def fibonacci_enchantment(n_numbers=10):
    """
    Cast the Fibonacci spell to generate the sacred sequence
    
    Args:
        n_numbers (int): Number of Fibonacci numbers to conjure
        
    Returns:
        list: The mystical Fibonacci sequence
    """
    print("🌟 Casting the Fibonacci Enchantment... 🌟")
    print("=" * 40)
    
    # Initialize the magical sequence
    if n_numbers <= 0:
        print("⚠️  The spell requires at least 1 number to conjure!")
        return []
    elif n_numbers == 1:
        fibonacci_nums = [0]
    else:
        fibonacci_nums = [0, 1]
    
    # Weave the mathematical magic
    print(f"🔮 Summoning the first {n_numbers} Fibonacci numbers...")
    
    for i in range(2, n_numbers):
        next_num = fibonacci_nums[i-1] + fibonacci_nums[i-2]
        fibonacci_nums.append(next_num)
        print(f"   ✨ {i+1}: {fibonacci_nums[i-2]} + {fibonacci_nums[i-1]} = {next_num}")
    
    return fibonacci_nums

def display_mystical_results(sequence):
    """Display the results in a magical format"""
    print("\n" + "=" * 40)
    print("🌙 THE FIBONACCI REVELATION 🌙")
    print("=" * 40)
    
    for i, num in enumerate(sequence, 1):
        stars = "⭐" * min(3, (i // 3) + 1)
        print(f"{stars} Position {i:2d}: {num:8d}")
    
    print(f"\n💫 The golden ratio approaches: {sequence[-1]/sequence[-2]:.6f}")
    print("   (The mystical φ ≈ 1.618034...)")
    print("\n🌿 These numbers appear in:")
    print("   • Flower petals   • Pinecone spirals")
    print("   • Nautilus shells • Tree branches")
    print("   • Galaxy arms     • Human proportions")

if __name__ == "__main__":
    # Cast the spell for the first 10 numbers
    magical_sequence = fibonacci_enchantment(10)
    display_mystical_results(magical_sequence)
    
    print("\n🧙‍♂️ The spell is complete! The ancient wisdom has been revealed! ✨")