#!/usr/bin/env python3
"""
STL Validation Utility — Satori Growth Tool
Checks generated STL files for common issues before Blender import.
"""

import struct
import sys
import os
from pathlib import Path


def validate_binary_stl(filepath):
    """Validate a binary STL file."""
    issues = []
    warnings = []
    
    path = Path(filepath)
    if not path.exists():
        return None, [f"File not found: {filepath}"]
    
    file_size = path.stat().st_size
    
    with open(filepath, 'rb') as f:
        # Read header (80 bytes)
        header = f.read(80)
        if len(header) < 80:
            issues.append("File too small — missing or truncated header")
            return None, issues
        
        # Read triangle count (4 bytes, little-endian uint32)
        count_bytes = f.read(4)
        if len(count_bytes) < 4:
            issues.append("File truncated — missing triangle count")
            return None, issues
        
        triangle_count = struct.unpack('<I', count_bytes)[0]
        
        # Validate expected file size
        expected_size = 80 + 4 + (triangle_count * 50)
        if file_size != expected_size:
            issues.append(
                f"File size mismatch: expected {expected_size} bytes "
                f"({triangle_count} triangles), got {file_size} bytes"
            )
        
        if triangle_count == 0:
            issues.append("Zero triangles — empty geometry")
            return triangle_count, issues
        
        # Sample triangles for validity
        bad_normals = 0
        degenerate = 0
        checked = 0
        
        # Check every triangle (or up to 10000 for large files)
        check_limit = min(triangle_count, 10000)
        step = max(1, triangle_count // check_limit)
        
        for i in range(0, triangle_count, step):
            f.seek(84 + i * 50)
            tri_bytes = f.read(50)
            if len(tri_bytes) < 50:
                issues.append(f"Truncated triangle data at triangle {i}")
                break
            
            # Unpack: normal (3 floats) + 3 vertices (9 floats) + attribute (1 uint16)
            values = struct.unpack('<12fH', tri_bytes)
            nx, ny, nz = values[0], values[1], values[2]
            
            # Check for NaN/Inf in normal
            import math
            if any(not math.isfinite(v) for v in [nx, ny, nz]):
                bad_normals += 1
            
            # Check for degenerate triangle (all vertices same)
            v1 = values[3:6]
            v2 = values[6:9]
            v3 = values[9:12]
            if v1 == v2 or v2 == v3 or v1 == v3:
                degenerate += 1
            
            checked += 1
        
        if bad_normals > 0:
            warnings.append(f"{bad_normals}/{checked} sampled triangles have invalid normals")
        if degenerate > 0:
            warnings.append(f"{degenerate}/{checked} sampled triangles are degenerate")
        
        # Size assessment
        if triangle_count < 100:
            warnings.append(f"Very low triangle count ({triangle_count}) — may be near-empty geometry")
        elif triangle_count > 2_000_000:
            warnings.append(f"Very high triangle count ({triangle_count:,}) — may cause Blender performance issues")
    
    return triangle_count, issues, warnings


def check_stl(filepath):
    """Check an STL file and print a report."""
    print(f"\n{'='*60}")
    print(f"Checking: {filepath}")
    print(f"{'='*60}")
    
    result = validate_binary_stl(filepath)
    
    if result is None:
        triangle_count, issues = None, result[1]
        warnings = []
    elif len(result) == 3:
        triangle_count, issues, warnings = result
    else:
        triangle_count, issues = result
        warnings = []
    
    if triangle_count is not None:
        print(f"Triangles: {triangle_count:,}")
        file_size = Path(filepath).stat().st_size / 1024
        print(f"File size: {file_size:.1f} KB")
    
    if not issues and not warnings:
        print("✓ Valid STL — no issues found")
    else:
        for issue in issues:
            print(f"✗ ERROR: {issue}")
        for warning in warnings:
            print(f"⚠ WARNING: {warning}")
    
    return len(issues) == 0


def main():
    if len(sys.argv) < 2:
        # Check all STL files in outputs directory
        outputs_dir = Path(__file__).parent.parent / "outputs"
        if not outputs_dir.exists():
            print("Usage: python validate_stl.py <file.stl> [file2.stl ...]")
            print("       python validate_stl.py  (checks all files in ../outputs/)")
            sys.exit(1)
        
        stl_files = list(outputs_dir.glob("*.stl"))
        if not stl_files:
            print(f"No STL files found in {outputs_dir}")
            sys.exit(0)
        
        print(f"Found {len(stl_files)} STL files in outputs/")
        all_valid = True
        for stl_file in sorted(stl_files):
            valid = check_stl(stl_file)
            all_valid = all_valid and valid
        
        print(f"\n{'='*60}")
        if all_valid:
            print("✓ All files valid")
        else:
            print("✗ Some files have errors — see above")
        sys.exit(0 if all_valid else 1)
    
    else:
        all_valid = True
        for filepath in sys.argv[1:]:
            valid = check_stl(filepath)
            all_valid = all_valid and valid
        sys.exit(0 if all_valid else 1)


if __name__ == "__main__":
    main()
