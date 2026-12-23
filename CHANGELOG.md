## [1.7.1](https://github.com/obviyus/pong/compare/v1.7.0...v1.7.1) (2026-12-23)


### Bug Fixes

* recover after going offline and run on older Linux ([#14](https://github.com/obviyus/pong/issues/14)) ([7ac5c5c](https://github.com/obviyus/pong/commit/7ac5c5ca28c517268efdb690416d2e32dfb677fd))

# [1.7.0](https://github.com/obviyus/pong/compare/v1.6.3...v1.7.0) (2026-12-23)


### Features

* rewrite pong in Blood ([#13](https://github.com/obviyus/pong/issues/13)) ([f8ff86d](https://github.com/obviyus/pong/commit/f8ff86d1e5a56ae8678b49b8a68d15b06493061b))

## [1.6.3](https://github.com/obviyus/pong/compare/v1.6.2...v1.6.3) (2026-09-18)


### Bug Fixes

* share HTTP client and restore terminal on panic ([#12](https://github.com/obviyus/pong/issues/12)) ([a02fd8b](https://github.com/obviyus/pong/commit/a02fd8b404052bbf9536822e441a5a7c60356daf))

## [1.6.2](https://github.com/obviyus/pong/compare/v1.6.1...v1.6.2) (2026-09-07)


### Bug Fixes

* correct latency statistics and restore terminal before shutdown ([0bf890d](https://github.com/obviyus/pong/commit/0bf890d75b2c352f6d8b7f23cf4c9ed116416e64))

## [1.6.1](https://github.com/obviyus/pong/compare/v1.6.0...v1.6.1) (2026-05-29)


### Bug Fixes

* **runtime:** preserve terminal cleanup on worker panic ([49101b1](https://github.com/obviyus/pong/commit/49101b13e151441097a7a5e1fbcb50308d5a914d))

# [1.6.0](https://github.com/obviyus/pong/compare/v1.5.0...v1.6.0) (2026-02-12)


### Features

* **core:** migrate pong from zig to rust ([226102f](https://github.com/obviyus/pong/commit/226102fdb7174d8799ede6b55a0cb12381a27d62))
* enhance column width handling and dynamic offsets in render function ([78c232a](https://github.com/obviyus/pong/commit/78c232ab797fa3d827cb3dc109b4c6ecced0cb9c))


### Performance Improvements

* lock-free double-buffering for SharedStat ([4490d75](https://github.com/obviyus/pong/commit/4490d75c3fbcfc37318682063ef74eccd4a6c4d3))
* **runtime:** remove busy wakeups and reduce render churn ([3f7132d](https://github.com/obviyus/pong/commit/3f7132dc4a76e937d44f613fdd7f331385ee9c50))
* **stats:** use selection for percentile updates ([ed239a7](https://github.com/obviyus/pong/commit/ed239a7bb8a4db1ce119de30c7ba151e1d6e08d3))
* use Welford's algorithm for incremental stats computation ([be04f88](https://github.com/obviyus/pong/commit/be04f885da69862146f3cfe8bdc8d580829eb02e))

# [1.5.0](https://github.com/obviyus/pong/compare/v1.4.0...v1.5.0) (2025-10-27)


### Bug Fixes

* iterate over the slice shared_stats, not the fixed array ([0e7177a](https://github.com/obviyus/pong/commit/0e7177a697c411b6ae32cf1beb86851c8ba97055))


### Features

* fold region stats initialization together with thread spawning ([728f133](https://github.com/obviyus/pong/commit/728f133b26acb3eb29eb531227e99709efb4a0ce))

# [1.4.0](https://github.com/obviyus/pong/compare/v1.3.0...v1.4.0) (2025-10-27)


### Bug Fixes

* do not include warmup samples in display ([46fb1d4](https://github.com/obviyus/pong/commit/46fb1d4de9b2dd66ca200817a94f9634201aaceb))


### Features

* add --help flag ([f5e2c59](https://github.com/obviyus/pong/commit/f5e2c592e9054759d74280dc15e1e34eb36790ab))
* warmup loading spinner ([d723650](https://github.com/obviyus/pong/commit/d7236501b80dc4fe67432ed0e95ab43eb13ac149))

# [1.3.0](https://github.com/obviyus/pong/compare/v1.2.0...v1.3.0) (2025-10-27)


### Features

* warmup time arg ([c9eb6da](https://github.com/obviyus/pong/commit/c9eb6dac9710721f9d57f8bd837a690bea61f212))

# [1.2.0](https://github.com/obviyus/pong/compare/v1.1.0...v1.2.0) (2025-10-27)


### Bug Fixes

* remove -zig suffix ([ef58833](https://github.com/obviyus/pong/commit/ef588335c3ef102c2c2719ae027c1e7df2837342))


### Features

* eliminate render-frama arena ([3668aca](https://github.com/obviyus/pong/commit/3668aca4a1e31d1615c262295b14de6011dd2553))
* right align headers in table ([3f51f78](https://github.com/obviyus/pong/commit/3f51f78d9a130d81d8f3b4d179b873dc7b75c9c7))
* store and show sample count for a run ([f7cb224](https://github.com/obviyus/pong/commit/f7cb2247b82a7be40fad4b5d7e32027005f6901b))
* use a sorted index vuffer instead of a per frame snapshot ([5aaac32](https://github.com/obviyus/pong/commit/5aaac3224553f15035b153ea85d37a26ffc7ae5e))

# [1.1.0](https://github.com/obviyus/pong/compare/v1.0.9...v1.1.0) (2025-01-28)


### Features

* refactor and move PingStats to a new module with improved statistics caching ([2b8dc12](https://github.com/obviyus/pong/commit/2b8dc1230e101007e8f11c04fdd0e4014342f739))

## [1.0.9](https://github.com/obviyus/pong/compare/v1.0.8...v1.0.9) (2024-10-21)


### Bug Fixes

* rename binaries for release ([e2e1fac](https://github.com/obviyus/pong/commit/e2e1facb01cf3980a5953ad5592e1c164b4f5d86))

## [1.0.8](https://github.com/obviyus/pong/compare/v1.0.7...v1.0.8) (2024-10-21)


### Bug Fixes

* clean up binary names in release ([17360c0](https://github.com/obviyus/pong/commit/17360c090f5549f998101c0123c61ed7e4b18b4d))

## [1.0.7](https://github.com/obviyus/pong/compare/v1.0.6...v1.0.7) (2024-10-21)


### Bug Fixes

* rename binaries to avoid conflicts ([5442e00](https://github.com/obviyus/pong/commit/5442e0019f04be0fb5bc10b24dc0975f56786bd1))

## [1.0.6](https://github.com/obviyus/pong/compare/v1.0.5...v1.0.6) (2024-10-21)


### Bug Fixes

* hardcoded binary paths ([964e4b8](https://github.com/obviyus/pong/commit/964e4b8e903102b17ce813c12379e8beebd979dd))

## [1.0.5](https://github.com/obviyus/pong/compare/v1.0.4...v1.0.5) (2024-10-21)


### Bug Fixes

* remove merge multiple ([84292e1](https://github.com/obviyus/pong/commit/84292e1a7f908b9828a46f3a78757e4ed59dffe7))

## [1.0.4](https://github.com/obviyus/pong/compare/v1.0.3...v1.0.4) (2024-10-21)


### Bug Fixes

* debug prints for binaries ([283774c](https://github.com/obviyus/pong/commit/283774c366235b2dfe6edcb2406ecbf2df81711f))

## [1.0.3](https://github.com/obviyus/pong/compare/v1.0.2...v1.0.3) (2024-10-21)


### Bug Fixes

* hardcode semantic release artifact paths ([c960cc5](https://github.com/obviyus/pong/commit/c960cc57f20df39b05e12dcf89f4363dca637939))

## [1.0.2](https://github.com/obviyus/pong/compare/v1.0.1...v1.0.2) (2024-10-21)


### Bug Fixes

* dummy commit to trigger CI ([8a9ac02](https://github.com/obviyus/pong/commit/8a9ac0243fe0c8d9903138437c32f78b2d4a8d37))

## [1.0.1](https://github.com/obviyus/pong/compare/v1.0.0...v1.0.1) (2024-10-21)


### Bug Fixes

* commit to trigger release ([a8702ff](https://github.com/obviyus/pong/commit/a8702ff50d99a23379f04f63e6dc4d2c250d6b4e))

# 1.0.0 (2024-10-20)


### Bug Fixes

* compress demo image ([cf06b3d](https://github.com/obviyus/pong/commit/cf06b3db5391a7629be76eac79e31531e66f843f))


### Features

* add p99 / p95 ([0d8887e](https://github.com/obviyus/pong/commit/0d8887edd1191e9c8958f1f7a214e524fcf90962))
* copy `stats` to reduce locking ([eb30ad9](https://github.com/obviyus/pong/commit/eb30ad9fcbf461067eb62f9d43f894e222f72454))
* include screenshot in readme ([f686344](https://github.com/obviyus/pong/commit/f68634471781525e90473286c89aeb6b034d61ea))
