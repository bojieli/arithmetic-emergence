# final long queue: per slot ~8-9 h of jobs; seeds disjoint from earlier stages (>=10)
import random
for slot in range(8):
    r = random.Random(slot); J = []
    sd = lambda: 100 + slot * 50 + len(J)
    # 1: box convergence N=384 (L=768)
    for tag, rule, fr in (('revpin', 'rev', 0), ('fzpin', 'rev', 1), ('origpin', 'orig', 0))[:2]:
        for rho in ('1e-4',):
            J.append('q8_L768_%s_r%s_s%d' % (tag, rho, sd()) + ' --N 384 --T 6000 --rho0 %s --sigv 0.15 --seed %d --rule %s --freeze %d --pin 1 --light 20 --full 100 --proj 1000' % (rho, sd(), rule, fr))
    # 2: resolution dx=1
    for i in range(6):
        tag, rule, fr = [('revpin', 'rev', 0), ('origpin', 'orig', 0), ('fzpin', 'rev', 1)][i % 3]
        J.append('q8_dx1_%s_s%d' % (tag, sd()) + ' --N 256 --dx 1 --dt 0.2 --T 4000 --rho0 1e-4 --sigv 0.15 --seed %d --rule %s --freeze %d --pin 1 --light 20 --full 100 --proj 1000' % (sd(), rule, fr))
    # 3: big boxes, long
    for i in range(10):
        rho, sv = r.choice([('1e-4', '0.15'), ('1e-4', '0.1'), ('2.5e-5', '0.1'), ('4e-4', '0.2'), ('2e-4', '0.15')])
        tag, rule, fr = [('revpin', 'rev', 0), ('origpin', 'orig', 0), ('fzpin', 'rev', 1), ('revpin', 'rev', 0)][i % 4]
        J.append('q8_L512_%s_r%s_v%s_s%d' % (tag, rho, sv, sd()) + ' --N 256 --T 10000 --rho0 %s --sigv %s --seed %d --rule %s --freeze %d --pin 1 --light 20 --full 100 --proj 1000' % (rho, sv, sd(), rule, fr))
    # 4: many seeds, N=128
    for i in range(25):
        rho, sv = r.choice([('1e-4', '0.15'), ('1e-4', '0.1'), ('2.5e-5', '0.05'), ('4e-4', '0.15'), ('2e-4', '0.2'), ('5e-5', '0.1')])
        tag, rule, fr, pin = [('revpin', 'rev', 0, 1), ('origpin', 'orig', 0, 1), ('fzpin', 'rev', 1, 1), ('revfree', 'rev', 0, 0), ('revpin', 'rev', 0, 1)][i % 5]
        J.append('q8_L256_%s_r%s_v%s_s%d' % (tag, rho, sv, sd()) + ' --N 128 --T 4000 --rho0 %s --sigv %s --seed %d --rule %s --freeze %d --pin %d --light 20 --full 50 --proj 1000' % (rho, sv, sd(), rule, fr, pin))
    # 5: 125-component
    for i in range(10):
        rho = ('1e-4', '4e-4')[i % 2]
        J.append('q8_y5_r%s_s%d' % (rho, sd()) + ' --N 128 --NY 5 --T 4000 --rho0 %s --seed %d --rule rev --pin 1 --ynoise 1e-3 --light 20 --full 200 --proj 1000' % (rho, sd()))
    # 6: very long runs (lifetimes)
    for i in range(4):
        J.append('q8_long_revpin_s%d' % sd() + ' --N 256 --T 30000 --rho0 1e-4 --sigv 0.15 --seed %d --rule rev --pin 1 --light 50 --full 200 --proj 3000' % sd())
    r.shuffle(J)
    open('jobs_q8_%d.txt' % slot, 'w').write('\n'.join(J) + '\n')
print('ok')
