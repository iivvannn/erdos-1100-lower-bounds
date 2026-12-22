// Second checker, written separately in JavaScript with BigInt: no shared code with verify.py.
// Primality by trial division up to sqrt(p) is too slow for p ~ 1e11, so we use a different test:
// a strong probable-prime test to the first 12 prime bases (deterministic for p < 3.18e23), and Pocklington above.
import { readFileSync } from 'fs';
const W = JSON.parse(readFileSync(new URL('./witnesses.json', import.meta.url)));
const powmod = (b, e, m) => { let r = 1n; b %= m; while (e > 0n) { if (e & 1n) r = r * b % m; b = b * b % m; e >>= 1n; } return r; };
function prime(n) {
  const B = [2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n];
  if (n < 2n) return false;
  for (const p of B) if (n % p === 0n) return n === p;
  let d = n - 1n, s = 0; while (d % 2n === 0n) { d /= 2n; s++; }
  outer: for (const a of B) { let x = powmod(a, d, n); if (x === 1n || x === n - 1n) continue;
    for (let i = 1; i < s; i++) { x = x * x % n; if (x === n - 1n) continue outer; } return false; }
  return true;
}
const gcd = (a, b) => { while (b) [a, b] = [b, a % b]; return a; };
const LIMIT = 318665857834031151167461n; // 12 bases above are deterministic below this bound
// Above LIMIT: Pocklington. q prime (q < LIMIT), q | n-1, q^2 > n, a^(n-1) = 1, gcd(a^((n-1)/q) - 1, n) = 1.
function provedPrime(n, cert) {
  if (n < LIMIT) return prime(n);
  const c = cert[n.toString()]; if (!c) return false;
  const q = BigInt(c.q), a = BigInt(c.a);
  return q < LIMIT && prime(q) && (n - 1n) % q === 0n && q * q > n && powmod(a, n - 1n, n) === 1n && gcd((powmod(a, (n - 1n) / q, n) - 1n + n) % n, n) === 1n;
}
let ok = true;
for (const w of W) {
  const ps = w.primes.map(BigInt);
  if (!ps.every(p => provedPrime(p, w.pocklington || {})) || new Set(w.primes).size !== ps.length) { console.log('bad primes', w.k); ok = false; continue; }
  const k = ps.length, divs = [];
  for (let s = 0; s < (1 << k); s++) { let d = 1n; for (let i = 0; i < k; i++) if (s >> i & 1) d *= ps[i]; divs.push(d); }
  divs.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
  let c = 0; for (let i = 0; i + 1 < divs.length; i++) { if (divs[i] === divs[i+1]) { ok = false; console.log('tie'); } if (gcd(divs[i], divs[i+1]) === 1n) c++; }
  console.log(`k=${k} counted=${c} claimed=${w.coprime_pairs}`); if (c !== w.coprime_pairs) ok = false;
}
console.log(ok ? 'PASS' : 'FAIL'); process.exit(ok ? 0 : 1);
