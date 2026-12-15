#%% scripts for syncing files local <-> NetworkImages
import glob as glob
import pickle
import filecmp

from pathlib import Path

SOURCE_DIR = Path("/Users/spurlock/Desktop/map-images")
#TARGET_DIR = Path("/Volumes/NetworkImages/Artifacts/Original_Digital_Photos_(JPG)")
#TARGET_DIR = Path("/Users/spurlock/Desktop/SYNC_TEST/")

# /Volumes/NetworkImages/Artifacts/Original_Digital_Photos_(JPG)
# TARGET_DIR = Path("/Users/spurlock/Desktop/SYNC_TEST/")

def save_jpg_paths(dir, pkl_fname):
    dbglob = dir.rglob("*.jpg", case_sensitive=False)
    paths = list(dbglob)
    with open(pkl_fname, "wb") as f:
        pickle.dump(paths,f)

def get_paths(pkl_fname):
    with open(pkl_fname, "rb") as f:
        data = pickle.load(f)
    return data

def sync(source_pkl, target_pkl):
    source_paths = get_paths(source_pkl)
    target_paths = get_paths(target_pkl)
    n_replaced = 0
    pairs = []
    for sp in source_paths:
        for tp in target_paths:
            if (Path(sp).name == Path(tp).name):
                if not (filecmp.cmp(Path(sp), Path(tp), shallow=False)):
                    n_replaced += 1
                    pairs.append((Path(sp), Path(tp)))
                    print(f"Replacement #{n_replaced}:\nOriginal:    {tp}\nReplacement: {sp}\n")

    with open("pairs.pkl", "wb") as f:
        pickle.dump(pairs, f)

    # report results
    print(f"""sync complete! yippee!  :D 
                Number source_paths: {len(list(source_paths))}
                Number target_paths: {len(list(target_paths))}
                Number replaced: {n_replaced}
                Pairs: {len(pairs)}
                """)


def main(use_cache=True, source_pkl=Path("./source_paths.pkl"), target_pkl=Path("./target_paths.pkl")):
    if not source_pkl.exists or not use_cache:
        save_jpg_paths(SOURCE_DIR, source_pkl)
    if not target_pkl.exists or not use_cache:
        save_jpg_paths(TARGET_DIR, target_pkl)

    if not Path("pairs.pkl").exists:
        sync(source_pkl, target_pkl)

    # DANGER !!! REPLACE THE FILE
    with open("pairs.pkl", "rb") as f:
        pairs = pickle.load(f)
    for sp, tp in pairs:
        print(sp, "\n", tp, "\n\n")
        Path(sp).copy(tp)

main()



"""
    # copy files
    for fpath in fpaths:
        for id in ids:
            if (id in fpath.name):
                fpath.copy_into(SAVE_DIR / Path(f"{id}/"))
                copied.append(fpath.name)
            else:
                not_found.append(fpath.name)
                
                """