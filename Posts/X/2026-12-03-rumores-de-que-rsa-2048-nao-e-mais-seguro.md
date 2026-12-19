---
titulo: "Rumores de que RSA-2048 não é mais seguro"
autor: "@franzbruckhoff"
rede: X
data: 2026-12-03
area: matematica-e-ciencia
url: https://x.com/franzbruckhoff/status/2128452499006751053
veredito: hype
tags: [post, rede/x, area/matematica-e-ciencia, veredito/hype, relevancia/media]
---
# Rumores de que RSA-2048 não é mais seguro

**@franzbruckhoff** · 2026-12-03 · [post original](https://x.com/franzbruckhoff/status/2128452499006751053) · ❤ 4920 · 🔖 5730

## Resumo
Segundo o autor, rumores de que o RSA de 2048 bits deixou de ser seguro ganharam probabilidade, e ele especula que avanços de IA em computação clássica e quântica podem ameaçar rapidamente a criptografia baseada em fatoração, log discreto, pareamentos e curvas elípticas. Ele lista algoritmos e curvas em risco e recomenda migrar para criptografia pós-quântica híbrida (por exemplo, X25519 com ML-KEM-768 no TLS 1.3 e OpenSSH 10.0 ou superior), tratar e-mails cifrados com RSA/ECC como inseguros para dados sensíveis e usar AES-256. O próprio autor ressalva que a parte sobre uma descoberta ainda não revelada é especulativa e sem evidência concreta.

## Avaliação
- **Veredito:** hype — Números/claims extraordinários sem fonte primária verificável no post; tratar como hype até reproduzir.
- **Relevância:** média

## Texto original
> Just received new info. The rumors that 2048-bit RSA is no longer safe now have a substantially higher probability of being true.
>
> Classical cryptography based on integer factorization, discrete logarithms, pairings and elliptic curves is at near-term risk of being compromised by frontier AI and must be replaced as soon as possible.
>
> There is also reason to believe that a massive breakthrough in quantum computing might be imminent, largely driven by AI.
>
> Algorithms at risk include RSA, DH, DSA, ECDH, ECDSA, ECIES, EdDSA, ElGamal, MQV/ECMQV, BLS, Schnorr, and other classical DH/ECC-based PAKEs such as SRP.
>
> Curves and keys at risk include all classical RSA/DH key sizes, BLS12-381, BN254, Brainpool, Ed25519, Ed448, GOST, P-224, P-256, P-384, P-521, secp256k1, SM2, X25519, and X448.
>
> According to the NSA, and only if you can't yet upgrade straight to post-quantum cryptography (PQC), it may be fine to adopt 3,072-bit RSA and P-384 elliptic curve.
>
> Here is how you can secure your systems, in case you prefer not to get hacked anytime soon:
>
> 1) Upgrade immediately to OpenSSH 10.0+ so your SSH sessions are protected by hybrid post-quantum key exchange, and then disable classical key exchange (KEX) fallbacks.
>
> 2) Make sure you're using TLS 1.3 with hybrid post-quantum key exchange such as X25519 + ML-KEM-768 (FIPS 203) or even ML-KEM-1024 (CNSA 2.0).
>
> 3) Treat email encrypted by RSA or ECC, such as PGP or S/MIME as unsafe and do not use it for highly sensitive information, because attackers will be able to collect and then decrypt it likely soon.
>
> 4) Use SimpleX Chat (PQDR + Streamlined NTRU Prime), Apple-to-Apple iMessage (ML-KEM + P-256) with PQ3, or Signal (PQXDH + SPQR). Note that Signal's 2026 call vulnerability was due to a software bug (CVE-2026-113380) and not because their core cryptography was broken.
>
> 5) Immediately add 256-bit PSKs to your VPNs so your tunnel traffic stays safe.
>
> 6) Rotate ALL your credentials that have been sent via TLS or SSH without a secure post-quantum key exchange.
>
> 7) Immediately migrate PKI, any certificates and digital signatures to ML-DSA (FIPS 204) or SLH-DSA (FIPS 205) where that's supported.
>
> 8) If you develop hardware or software, sign it via stateful hash-based LMS, HSS, XMSS, or XMSS-MT with SHA-256 or 256-bit SHAKE256.
>
> 9) Use AES-256 or ChaCha20 for disk encryption, databases, backups, TLS/VPN, and use SHA-384, SHA-512, SHA-3, SHAKE256, BLAKE2b, or BLAKE3 instead of MD5 or SHA-1. Also avoid AES-128.
>
> 10) Use 3,072-bit RSA or P-384 only in places where you can't yet move to PQC, and if possible, isolate those systems so they won't compromise those that are quantum-safe.
>
> Do not sleep on this one.
>
> This is my personal and speculative take based on all the insight I have, and I don't have concrete evidence for the following, but it is worth bringing up: It seems plausible that frontier AI discovered something we are not yet being made aware of, and that the government and tech industry are coordinating to drastically accelerate the adoption of post-quantum security because of that.
>
> So if they did in fact discover something that compromises classical cryptography, then it seems highly plausible that other nations with similarly powerful AI systems, such as China, have made or will soon make the same discovery.
>
> Bitcoin is mostly safe at rest, except for Satoshi-era coins based on early P2PK outputs, reused addresses, and Taproot (P2TR) addresses. To secure your BTC, move it immediately into fresh, unused native SegWit addresses that hide your public key behind a hash, and repeat this each time you spend, until the post-quantum upgrade has been deployed and adopted.
>
> I'm cancelling all non-critical meetings today to focus on this.

---
Mapa: [Matemática, prova formal e ciência](../../Mapas/matematica-e-ciencia.md) · [Início](../../README.md)
