# Processing pipeline / 処理の流れ

1. Decode monocular video with presentation timestamps. Preserve dropped-frame gaps.
2. Estimate camera-to-world pose and metric depth. Use a fixed coordinate frame across the clip. Check scale drift before differentiating positions.
3. Track instances by class and ID. Associate depth with consistent object points and transform them into the same fixed frame.
4. Estimate velocity over valid intervals. Subtract ego velocity from object velocity in that frame, then rotate the result into the current ego axes if needed.
5. Forecast from the observed history and alternative control sequences. Record each intervention alongside its predicted risk.

現段階の実装は手順4の自車平面速度のみ。単眼推定の尺度誤差、カメラ取付角、振動、遮蔽は別途検証する。画像上の見かけの動きには自車運動が含まれる。カメラの移動方向と車体のヨー角は区別する。
