# 中部支部キャロム 大会運営

日本ビリヤード協会 中部支部のキャロム大会で使うウェブアプリ。GitHub Pages で公開しています。

- `docs/index.html` … アプリ本体（大会エントリー・組分け／運営依頼書・精算）

- `firestore.rules` … Firebase（プロジェクト chubu-carom）の保存ルール。Firebase の画面の「Firestore Database」→「ルール」に貼る内容

データは Firebase に保存して共有します。

- 事務局：Google アカウントでログインすると書き込めます（firestore.rules に書いたアカウントだけ）
- それ以外の人：共通パスワードで見るだけできます。共通パスワードは事務局が「選択肢・事務局」タブで設定・変更します
