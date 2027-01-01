# BlueGate direct apps

Lists of Android apps that connect directly (outside the VPN), per region.
The BlueGate VPN client downloads `dist/{region}.json`:
`{"country": "ir", "apps": ["com.example.app"]}` — package names only.

Edit `source/{region}.txt` (one package name per line), then run
`python3 scripts/validate-and-build.py` to regenerate `dist/`.
The list data is GPL-3.0 (see `LICENSE`), originally curated upstream in
arman-org/android-direct-apps; the lists are downloaded by the client, not
shipped in it.
