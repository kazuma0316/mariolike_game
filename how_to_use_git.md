# Git・GitHub 利用ガイド

## 1. Gitの初期設定（初回のみ）

Gitを[公式サイト](https://git-scm.com/)からインストールし、ターミナルで以下を実行する。

```bash
git --version
git config --global user.name "自分の名前"
git config --global user.email "自分のメールアドレス"
```

メールアドレスはGitHubに登録したもの、またはGitHubのnoreplyアドレスを使用する。

## 2. リポジトリの準備（初回のみ）

### 既存のリポジトリを使用する場合

GitHubからリポジトリのURLを取得し、ダウンロードする。

```bash
git clone https://github.com/USERNAME/REPOSITORY.git
cd REPOSITORY
```

ここまでは完了

### 新規リポジトリを作成する場合

GitHubで空のリポジトリを作成し、ローカルのプロジェクトフォルダ内で以下を実行する。

```bash
git init -b main
git remote add origin https://github.com/USERNAME/REPOSITORY.git
```

※ USERNAME、REPOSITORYは実際のユーザー名とリポジトリ名に置き換える。

## 3. git pushまでの流れ

既にclone済みのリポジトリで作業を始める場合は、編集前に最新の変更を取得する。

```bash
git pull --ff-only
```

ファイルを編集した後、以下の順番で実行する。

| コマンド | 内容 |
| --- | --- |
| `git status` | 変更されたファイルを確認する |
| `git add .` | 変更をコミット対象に追加する |
| `git commit -m "変更内容"` | 変更履歴をローカルに記録する |
| `git push` | コミットをGitHubに送信する |

実行例：

```bash
git status
git add .
git diff --staged
git commit -m "機能を追加"
git push
```

新規リポジトリや新しいブランチを初めてpushする場合は、`git push` の代わりに以下を実行する。

```bash
git push -u origin HEAD
```

GitHubの認証を求められた場合は、自分のアカウントで認証する。

**注意：** push前に不要なファイルやパスワード、APIキーなどが含まれていないか確認する。共同開発の場合は、チームで指定されたブランチにpushする。
