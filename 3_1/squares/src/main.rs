use std::io;
use std::io::prelude::*;

fn readlines() -> Vec<String> {
    let stdin = io::stdin();
    let stdin_lock = stdin.lock();
    let vec = stdin_lock.lines().filter_map(|l| l.ok()).collect();

    vec
}

fn main() {
    let inp = readlines();
    let h: usize = inp.len();
    let w: usize = (&inp).first().unwrap().len();
    let mut bitmap: Vec<Vec<bool>> = vec![vec![false; w]; h];

    for (i, x) in inp.iter().enumerate() {
        for (j, y) in x.chars().enumerate() {
            bitmap[i][j] = y == '#';
        }
    }

    let mut cnt: u32 = 0;
    for i in 0..h-1 {
        for j in 0..w-1 {
            if bitmap[i][j] {
                for k in j+1..w {
                    if bitmap[i][k] {
                        let off = k - j;
                        if i + off < h && bitmap[i+off][j] && bitmap[i+off][k] {
                            //println!("{} {} {} {}", i, j, k, off);
                            cnt += 1;
                        }
                    }
                }
            }
        }
    }

    println!("Found {} squares", cnt);
}
