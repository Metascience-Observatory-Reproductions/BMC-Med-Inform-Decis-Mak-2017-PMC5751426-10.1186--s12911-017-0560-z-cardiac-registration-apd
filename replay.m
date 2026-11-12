% Regenerate the CPD columns of Table 2 from MATLAB's default random stream and compare them
% with the published values in table2_apd.csv. Runs in MATLAB and in GNU Octave (Octave loads
% the MATLAB start-up state, Mersenne Twister seed 5489, from mt19937_seed5489_state.txt).

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end

A = rand(33, 4) * 10;   % columns: 202, 302, 402 control points (Table 2 CPD); 4th: Fig. 6 CPD x 100

% published Table 2 values: CSV columns 4, 7 and 10 are "202 CPD", "302 CPD", "402 CPD"
fid = fopen('table2_apd.csv');
fgetl(fid);   % header
pub = zeros(33, 3);
for i = 1:33
  f = strsplit(fgetl(fid), ',');
  pub(i, :) = [str2double(f{4}), str2double(f{7}), str2double(f{10})];
end
fclose(fid);

% published cells the stream does not reproduce (subjects), as in replay.py
miss = false(33, 3);
miss([2 3 4 6 9 12 15 31 32], 1) = true;
miss([2 3 6 12], 3) = true;

same = abs(pub - A(:, 1:3)) <= 0.005 + 1e-12;
names = {'202 CPD', '302 CPD', '402 CPD'};
for j = 1:3
  fprintf('Table 2 %s: %d of 33 published cells reproduced\n', names{j}, nnz(same(:, j)));
end
bad = nnz(same & miss) + nnz(~same & ~miss);
ok = nnz(same & ~miss); n = nnz(~miss);
fprintf('\n%d of %d claimed Table 2 cells reproduced in MATLAB/Octave.\n', ok, n);
if bad > 0
  exit(1);
end
