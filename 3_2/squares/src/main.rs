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
                for k in i..h {
                    for l in j+1..w {
                        if k == i && l == j {
                            continue;
                        }
                        //println!("{} {} {} {}", i, j, k, l);

                        if bitmap[k][l] {
                            let Some(offx) = l.checked_sub(j) else { continue; };
                            let Some(offy) = k.checked_sub(i) else { continue; };
                            let Some(oj) = j.checked_sub(offy) else { continue; };
                            let Some(ol) = l.checked_sub(offy) else { continue; };
                            //println!("{} {} _ {} {} | {} {} | {} {} _ {} {}",
                            //    i, j, k, l,
                            //    offx, offy,
                            //    i + offx, oj,
                            //    k + offx, ol);
                            if i + offx < h
                                    && bitmap[i+offx][oj]
                                    && k + offx < h
                                    && bitmap[k+offx][ol] {
                                cnt += 1
                            }
                        }
                    }
                }
            }
        }
    }

    println!("Found {} squares", cnt);
}
