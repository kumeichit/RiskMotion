# State contract / 状態の定義

Use seconds since clip start, metres and a fixed local ground plane with +X right and +Z forward at the first frame. Map camera coordinates to this plane before calling the example.

| Field | Meaning / 定義 |
| --- | --- |
| t_s | Frame time in seconds, strictly increasing / フレーム時刻 |
| x_m, z_m | Ground-plane position / 平面位置 |
| vx_mps, vz_mps | Displacement divided by elapsed time / 区間平均速度成分 |
| speed_mps | Planar velocity magnitude / 速さ |
| direction_deg | atan2(vx, vz) in degrees, positive right, null at rest / 移動方向 |

Planned object records add clip-local track ID, class, confidence, position and velocity in the same frame. Keep missing observations distinct from zero speed. Never differentiate across identity changes.

推定値は区間終端で利用可能になる。時刻の重複や逆転はエラーとし、物体IDの切り替わりや追跡欠落をまたぐ速度計算は避ける。
