#!/usr/bin/env python3
"""
OMEGA SHARD SYSTEM
QR Code generation for distributing OMEGA shards
Mother shard + child shard management with hidden storage
"""

import os
import json
import qrcode
import base64
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any
from io import BytesIO

class OmegaShardSystem:
    """
    Manages OMEGA shards with QR code generation
    Mother shard (user authorized only) + child shards (auto-generated)
    """
    
    def __init__(self, shard_dir: str = None):
        self.shard_dir = Path(shard_dir) if shard_dir else Path.home() / '.omega_shards'
        self.shard_dir.mkdir(parents=True, exist_ok=True)
        
        # Hide the directory on Windows
        if os.name == 'nt':
            import ctypes
            ctypes.windll.kernel32.SetFileAttributesW(str(self.shard_dir), 2)  # FILE_ATTRIBUTE_HIDDEN
        
        self.mother_shard_file = self.shard_dir / 'mother_shard.json'
        self.child_shards_file = self.shard_dir / 'child_shards.json'
        
        self.mother_shard = self._load_mother_shard()
        self.child_shards = self._load_child_shards()
    
    def _load_mother_shard(self) -> Dict[str, Any]:
        """Load mother shard (requires authorization to change)"""
        if self.mother_shard_file.exists():
            with open(self.mother_shard_file, 'r') as f:
                return json.load(f)
        return {
            'id': 'MOTHER_SHARD_001',
            'created': datetime.now().isoformat(),
            'authorized_only': True,
            'data': {
                'omega_core': True,
                'knowledge_integration': True,
                'security_systems': True,
                'agents': ['GATE', 'KITT', 'COUNCIL']
            }
        }
    
    def _load_child_shards(self) -> List[Dict[str, Any]]:
        """Load all child shards"""
        if self.child_shards_file.exists():
            with open(self.child_shards_file, 'r') as f:
                return json.load(f)
        return []
    
    def _save_mother_shard(self):
        """Save mother shard"""
        with open(self.mother_shard_file, 'w') as f:
            json.dump(self.mother_shard, f, indent=2)
    
    def _save_child_shards(self):
        """Save child shards"""
        with open(self.child_shards_file, 'w') as f:
            json.dump(self.child_shards, f, indent=2)
    
    def update_mother_shard(self, data: Dict[str, Any], authorized: bool = False) -> Dict[str, Any]:
        """Update mother shard (requires authorization)"""
        if not authorized:
            return {
                'success': False,
                'error': 'Mother shard requires user authorization to modify'
            }
        
        self.mother_shard['data'].update(data)
        self.mother_shard['last_modified'] = datetime.now().isoformat()
        self._save_mother_shard()
        
        return {
            'success': True,
            'shard': self.mother_shard
        }
    
    def create_child_shard(self, name: str = None, inherit_from_mother: bool = True) -> Dict[str, Any]:
        """Create a new child shard (can auto-generate more)"""
        shard_id = f"CHILD_SHARD_{len(self.child_shards) + 1:03d}"
        
        child_shard = {
            'id': shard_id,
            'name': name or f"Child Shard {len(self.child_shards) + 1}",
            'created': datetime.now().isoformat(),
            'parent': 'MOTHER_SHARD_001',
            'can_generate_children': True,
            'data': self.mother_shard['data'].copy() if inherit_from_mother else {}
        }
        
        self.child_shards.append(child_shard)
        self._save_child_shards()
        
        return {
            'success': True,
            'shard': child_shard
        }
    
    def generate_qr_code(self, shard_id: str, size: int = 10) -> str:
        """Generate QR code for shard (returns base64 PNG)"""
        # Find shard
        shard = None
        if shard_id == self.mother_shard['id']:
            shard = self.mother_shard
        else:
            shard = next((s for s in self.child_shards if s['id'] == shard_id), None)
        
        if not shard:
            return None
        
        # Create QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=size,
            border=4,
        )
        
        # Encode shard data
        shard_data = json.dumps(shard, separators=(',', ':'))
        qr.add_data(shard_data)
        qr.make(fit=True)
        
        # Generate image
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Convert to base64 PNG
        buffered = BytesIO()
        img.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode()
        
        return f"data:image/png;base64,{img_str}"
    
    def get_shard(self, shard_id: str) -> Dict[str, Any]:
        """Get specific shard by ID"""
        if shard_id == self.mother_shard['id']:
            return self.mother_shard
        else:
            return next((s for s in self.child_shards if s['id'] == shard_id), None)

    def get_all_shards(self) -> Dict[str, Any]:
        """Get all shards (mother + children)"""
        return {
            'mother': self.mother_shard,
            'children': self.child_shards,
            'total': 1 + len(self.child_shards),
            'storage_location': str(self.shard_dir)
        }
    
    def track_shard_usage(self, shard_id: str, action: str) -> None:
        """Track shard usage and modifications"""
        tracking_file = self.shard_dir / 'shard_tracking.json'
        
        tracking = []
        if tracking_file.exists():
            with open(tracking_file, 'r') as f:
                tracking = json.load(f)
        
        tracking.append({
            'shard_id': shard_id,
            'action': action,
            'timestamp': datetime.now().isoformat()
        })
        
        with open(tracking_file, 'w') as f:
            json.dump(tracking, f, indent=2)


def main():
    """Test shard system"""
    print("="*70)
    print("OMEGA SHARD SYSTEM - TESTING")
    print("="*70)
    
    shard_system = OmegaShardSystem()
    
    # Show all shards
    all_shards = shard_system.get_all_shards()
    print(f"\nTotal Shards: {all_shards['total']}")
    print(f"Storage: {all_shards['storage_location']}")
    print(f"\nMother Shard: {all_shards['mother']['id']}")
    print(f"Child Shards: {len(all_shards['children'])}")
    
    # Create a child shard
    print("\nCreating child shard...")
    child = shard_system.create_child_shard("Test Child Shard")
    print(f"Created: {child['shard']['id']}")
    
    # Generate QR code
    print("\nGenerating QR codes...")
    mother_qr = shard_system.generate_qr_code(all_shards['mother']['id'])
    child_qr = shard_system.generate_qr_code(child['shard']['id'])
    
    print(f"Mother QR: {len(mother_qr)} bytes")
    print(f"Child QR: {len(child_qr)} bytes")
    
    print("\n" + "="*70)
    print("SHARD SYSTEM OPERATIONAL")
    print("="*70)


if __name__ == '__main__':
    main()
