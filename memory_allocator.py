class MemoryBlock:
    def __init__(self, start, size, allocated=False):
        self.start = start
        self.size = size
        self.allocated = allocated

class MemoryAllocator:
    def __init__(self, total_size=1024):
        self.total_size = total_size
        self.blocks = [MemoryBlock(0, total_size, False)]
    
    def malloc(self, size, strategy='first-fit'):
        if strategy == 'first-fit':
            return self._first_fit(size)
        elif strategy == 'best-fit':
            return self._best_fit(size)
        return None
    
    def _first_fit(self, size):
        for block in self.blocks:
            if not block.allocated and block.size >= size:
                return self._allocate_block(block, size)
        return None
    
    def _best_fit(self, size):
        best_block = None
        min_diff = float('inf')
        
        for block in self.blocks:
            if not block.allocated and block.size >= size:
                diff = block.size - size
                if diff < min_diff:
                    min_diff = diff
                    best_block = block
        
        if best_block:
            return self._allocate_block(best_block, size)
        return None
    
    def _allocate_block(self, block, size):
        if block.size > size:
            new_block = MemoryBlock(block.start + size, block.size - size, False)
            self.blocks.insert(self.blocks.index(block) + 1, new_block)
            block.size = size
        
        block.allocated = True
        return block.start
    
    def free(self, address):
        for block in self.blocks:
            if block.start == address and block.allocated:
                block.allocated = False
                self._merge_blocks()
                return True
        return False
    
    def _merge_blocks(self):
        i = 0
        while i < len(self.blocks) - 1:
            if not self.blocks[i].allocated and not self.blocks[i + 1].allocated:
                self.blocks[i].size += self.blocks[i + 1].size
                self.blocks.pop(i + 1)
            else:
                i += 1
    
    def display(self):
        for block in self.blocks:
            status = "ALLOCATED" if block.allocated else "FREE"
            print(f"[{block.start}:{block.start + block.size}] {status} ({block.size} bytes)")

if __name__ == "__main__":
    print("\n=== MEMORY ALLOCATOR ===")
    size = int(input("Enter total memory size (bytes): "))
    allocator = MemoryAllocator(size)
    
    while True:
        print("\n" + "="*40)
        print("1. Allocate Memory (malloc)")
        print("2. Free Memory")
        print("3. Display Memory State")
        print("4. Exit")
        choice = input("Enter choice: ")
        
        if choice == '1':
            size = int(input("Enter size to allocate: "))
            print("Strategy: 1=first-fit, 2=best-fit")
            strategy = input("Choose strategy: ")
            strat = 'first-fit' if strategy == '1' else 'best-fit'
            
            addr = allocator.malloc(size, strat)
            if addr is not None:
                print(f"✓ Allocated {size} bytes at address {addr}")
            else:
                print("✗ Allocation failed (not enough memory)")
        elif choice == '2':
            addr = int(input("Enter address to free: "))
            if allocator.free(addr):
                print(f"✓ Freed memory at address {addr}")
            else:
                print("✗ Invalid address")
        elif choice == '3':
            print("\nMemory State:")
            allocator.display()
        elif choice == '4':
            break
