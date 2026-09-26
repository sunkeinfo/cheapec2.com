# -*- coding: utf-8 -*-
"""Generate the 5 remaining series pages from the T3 template pattern."""
import os, io
from decimal import Decimal, ROUND_HALF_UP

ROOT = r"C:\Users\sunke\Desktop\cheapec2.com"

def d(x):
    return Decimal(str(x))

def our_price(od, disc):
    return (d(od) * (1 - d(disc) / 100)).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)

OVERRIDES = {"m5.2xlarge": "0.2956", "c6in.4xlarge": "0.6473"}

def fmt(x):
    s = str(x)
    return s + ".0000" if "." not in s else s

def rows(sizes, disc):
    out = []
    for size, vcpu, mem, net, ebs, od in sizes:
        our = OVERRIDES.get(size, our_price(od, disc))
        out.append(
            '<tr>\n'
            f'<td class="inst">{size}</td>\n'
            f'<td class="num" data-sort="{vcpu}">{vcpu} vCPU</td>\n'
            f'<td class="num">{mem} GiB</td>\n'
            f'<td class="num">{net} Gbps</td>\n'
            f'<td class="num">{ebs} Mbps</td>\n'
            f'<td class="num od-price" data-od="{od}">${fmt(od)}</td>\n'
            f'<td class="num our-price" data-h="{our}">${fmt(our)}</td>\n'
            f'<td class="num"><span class="sav sav--{disc}">{disc}% OFF</span></td>\n'
            '</tr>'
        )
    return "\n".join(out)

NAV = """<nav class="nav" aria-label="Main navigation">
  <div class="wrap nav-inner">
    <a class="logo" href="../index.html">cheap<span>EC2</span>.com<small>AWS EC2 DISCOUNT RESELLER</small></a>
    <button class="nav-burger" aria-expanded="false" aria-label="Toggle menu">Menu <span aria-hidden="true">&#9776;</span></button>
    <div class="nav-links">
      <a class="nav-link" href="../index.html#pricing">Pricing</a>
      <div class="nav-item">
        <a class="nav-link" href="../index.html#series">Instance Series <span class="nav-caret" aria-hidden="true">&#9662;</span></a>
        <div class="dropdown">
          <a href="../cheap-t3-instance-aws-ec2/">T3 <span class="dd-badge">15% OFF</span></a>
          <a href="../cheap-t4g-instance-aws-ec2/">T4g <span class="dd-badge">20% OFF</span></a>
          <a href="../cheap-m5-instance-aws-ec2/">M5 <span class="dd-badge">23% OFF</span></a>
          <a href="../cheap-c7g-instance-aws-ec2/">C7g <span class="dd-badge">25% OFF</span></a>
          <a href="../cheap-c6in-instance-aws-ec2/">C6in <span class="dd-badge">30% OFF</span></a>
          <a href="../cheap-r5-instance-aws-ec2/">R5 <span class="dd-badge">35% OFF</span></a>
        </div>
      </div>
      <div class="nav-item">
        <a class="nav-link" href="../index.html#solutions">Solutions <span class="nav-caret" aria-hidden="true">&#9662;</span></a>
        <div class="dropdown">
          <a href="../aws-high-quota-ec2-sub-account/">High-Quota Sub-Accounts<span class="dd-note">Unlock C6in / R5 / GPU quotas</span></a>
          <a href="../prepaid-aws-account-no-credit-card/">Prepaid, No Credit Card<span class="dd-note">USDT / crypto / local transfer</span></a>
          <a href="../aws-savings-plan-alternative/">Savings Plan Alternative<span class="dd-note">No 1-3 year lock-in</span></a>
        </div>
      </div>
      <a class="nav-link" href="../faq/">FAQ</a>
      <a class="btn btn-primary btn-sm nav-cta" href="../aws-high-quota-ec2-sub-account/">Get an Account</a>
    </div>
  </div>
</nav>"""

FOOTER = """<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="logo" href="../index.html">cheap<span>EC2</span>.com</a>
        <p class="brand-txt">Discounted AWS EC2 sub-accounts with high vCPU quotas and prepaid billing. Save up to 35% off on-demand, with zero commitment.</p>
      </div>
      <div>
        <h4>INSTANCE SERIES</h4>
        <a href="../cheap-t3-instance-aws-ec2/">T3 &mdash; 15% OFF</a>
        <a href="../cheap-t4g-instance-aws-ec2/">T4g &mdash; 20% OFF</a>
        <a href="../cheap-m5-instance-aws-ec2/">M5 &mdash; 23% OFF</a>
        <a href="../cheap-c7g-instance-aws-ec2/">C7g &mdash; 25% OFF</a>
        <a href="../cheap-c6in-instance-aws-ec2/">C6in &mdash; 30% OFF</a>
        <a href="../cheap-r5-instance-aws-ec2/">R5 &mdash; 35% OFF</a>
      </div>
      <div>
        <h4>SOLUTIONS</h4>
        <a href="../aws-high-quota-ec2-sub-account/">High-Quota Sub-Accounts</a>
        <a href="../prepaid-aws-account-no-credit-card/">Prepaid, No Credit Card</a>
        <a href="../aws-savings-plan-alternative/">Savings Plan Alternative</a>
        <a href="../faq/">FAQ</a>
      </div>
      <div>
        <h4>CONTACT</h4>
        <a href="mailto:hello@cheapec2.com">hello@cheapec2.com</a>
        <a href="../faq/">Help Center</a>
        <a href="../index.html">Back to home</a>
      </div>
    </div>
    <div class="footer-bottom">
      <p>CheapEC2.com is an independent reseller of AWS EC2 sub-account capacity. AWS and Amazon EC2 are trademarks of Amazon Web Services, Inc. Reference AWS On-Demand prices are indicative us-east-1 Linux rates as of <span data-year>2026</span> and may change; final pricing is confirmed at checkout. Nothing on this site is financial, legal or tax advice.</p>
      <p class="copy">&copy; <span data-year>2026</span> CheapEC2.com &middot; All rights reserved.</p>
    </div>
  </div>
</footer>"""

def faq_html(items):
    parts = []
    for q, a in items:
        parts.append(
            '<details class="faq">\n'
            f'<summary>{q}<span class="chev" aria-hidden="true">&#9662;</span></summary>\n'
            f'<div class="faq-a"><p>{a}</p></div>\n'
            '</details>'
        )
    return "\n".join(parts)

def faq_json(items3):
    return ',\n'.join(
        '{\n"@type": "Question",\n"name": "' + q.replace('"', "'") + '",\n'
        '"acceptedAnswer": { "@type": "Answer", "text": "' + a.replace('"', "'") + '" }\n}'
        for q, a in items3
    )

def card_html(icon, h, p):
    return f'<div class="card reveal">\n<img class="ico" src="../assets/icons/{icon}.png" alt="">\n<h3>{h}</h3>\n<p>{p}</p>\n</div>'

def link_grid(exclude):
    cells = [
        ("cheap-t3-instance-aws-ec2/", "Cheap T3", "15% OFF &middot; burstable general"),
        ("cheap-t4g-instance-aws-ec2/", "Cheap T4g", "20% OFF &middot; ARM Graviton2"),
        ("cheap-m5-instance-aws-ec2/", "Cheap M5", "23% OFF &middot; general purpose"),
        ("cheap-c7g-instance-aws-ec2/", "Cheap C7g", "25% OFF &middot; compute optimized"),
        ("cheap-c6in-instance-aws-ec2/", "Cheap C6in", "30% OFF &middot; high bandwidth"),
        ("cheap-r5-instance-aws-ec2/", "Cheap R5", "35% OFF &middot; high memory"),
    ]
    out = [f'<a class="link-cell" href="../{u}"><b>{t}</b><span>{d}</span></a>' for u, t, d in cells if u != exclude]
    out.append('<a class="link-cell" href="../index.html#pricing"><b>All pricing</b><span>Home comparison table</span></a>')
    return "\n".join(out)

def steps_html(fam, size_note):
    return f"""<div class="steps">
        <div class="step reveal"><span class="n">1</span><h3>Create your sub-account</h3><p>Tell us the region and family you need. We provision a fully isolated AWS sub-account with quotas already raised.</p></div>
        <div class="step reveal"><span class="n">2</span><h3>Top up prepaid balance</h3><p>Fund with USDT, crypto or local bank transfer. No credit card, no AWS invoice risk.</p></div>
        <div class="step reveal"><span class="n">3</span><h3>Launch and scale</h3><p>Sign in to the sub-account console, pick any {fam} size ({size_note}) and launch at the tier discount &mdash; metered per second.</p></div>
      </div>"""

FAMS = [
    dict(
        slug="t4g", disc=20, sav="sav--20",
        title="Cheap AWS T4g Instances: Save up to 20% | ARM Graviton EC2 Reseller",
        og="Cheap AWS T4g Instances: Save up to 20%",
        desc="Get discounted AWS T4g (t4g.nano to t4g.16xlarge) ARM Graviton2 EC2 instances at up to 20% off on-demand. Prepaid billing, high vCPU quota ready, no 1-3 year Savings Plan lock-in required.",
        h1="Discounted AWS T4g ARM Graviton EC2 Instances",
        sub="Run ARM / Graviton2 workloads on AWS T4g at <strong>20% off</strong> the official on-demand price &mdash; from <span class=\"mono\">t4g.nano</span> to <span class=\"mono\">t4g.16xlarge</span>. Prepaid billing, quotas pre-applied, and no 1&ndash;3 year Savings Plan commitment.",
        range="t4g.nano to t4g.16xlarge",
        why_head="Why buy T4g from us",
        why_sub="The ARM price-performance family, discounted deeper than T3.",
        cards=[
            ("gear", "ARM price-performance", "Graviton2 delivers up to 40% better price-performance than comparable x86 instances &mdash; and our 20% discount makes an already-cheap family even cheaper."),
            ("chart", "Big sizes, pre-applied quota", "t4g.16xlarge packs 64 vCPUs and 256 GiB. Our sub-accounts skip the quota wait, so large ARM fleets launch immediately."),
            ("cart", "No card, no commitment", "Prepaid balance, per-second metering, stop any time. No credit card on file, no Savings Plan to unwind."),
        ],
        cmp_fam="T4g", cmp_size="t4g.2xlarge", cmp_od="$0.2688", cmp_our="$0.2150", cmp_disc="20% off, always",
        faq_head="T4g questions, answered",
        faq=[
            ("How do I get discount rates on AWS T4g instances without a 3-year Savings Plan?", "CheapEC2.com provides managed AWS sub-accounts under consolidated billing, allowing you to run T4g instances at up to 20% off with pay-as-you-go balance."),
            ("Is T4g cheaper to run than T3?", "For steady, moderate-CPU workloads T4g delivers up to 40% better price-performance than T3. Both families are discounted here &mdash; 20% and 15% respectively."),
            ("Do I need a credit card to use a T4g sub-account?", "No. Fund the account with USDT, crypto or local bank transfer before launching instances."),
            ("Which OS images run on Graviton2?", "Amazon Linux 2, Ubuntu, RHEL, SUSE and Debian all support Graviton2 &mdash; your ARM-native stack runs as-is."),
        ],
        cta_h2="Launch your T4g fleet at 20% off",
        sizes=[("t4g.nano",2,0.5,"Up to 5","Up to 2,085",0.0042),("t4g.micro",2,1,"Up to 5","Up to 2,085",0.0084),("t4g.small",2,2,"Up to 5","Up to 2,085",0.0168),("t4g.medium",2,4,"Up to 5","Up to 2,085",0.0336),("t4g.large",2,8,"Up to 5","Up to 2,780",0.0672),("t4g.xlarge",4,16,"Up to 5","Up to 2,780",0.1344),("t4g.2xlarge",8,32,"Up to 5","Up to 2,780",0.2688),("t4g.4xlarge",16,64,"Up to 5","Up to 2,780",0.5376),("t4g.8xlarge",32,128,"Up to 5","Up to 2,780",1.0752),("t4g.16xlarge",64,256,"Up to 5","Up to 2,780",2.1504)],
    ),
    dict(
        slug="m5", disc=23, sav="sav--23",
        title="Cheap AWS M5 Instances: Save up to 23% | General Purpose EC2 Reseller",
        og="Cheap AWS M5 Instances: Save up to 23%",
        desc="Get discounted AWS M5 (m5.large to m5.24xlarge) general purpose EC2 instances at up to 23% off on-demand. Prepaid billing, high vCPU quota ready, no 1-3 year Savings Plan lock-in required.",
        h1="Discounted AWS M5 General-Purpose EC2 Instances",
        sub="Run balanced production workloads on AWS M5 at <strong>23% off</strong> the official on-demand price &mdash; from <span class=\"mono\">m5.large</span> to <span class=\"mono\">m5.24xlarge</span>. Prepaid billing, quotas pre-applied, and no 1&ndash;3 year Savings Plan commitment.",
        range="m5.large to m5.24xlarge",
        why_head="Why buy M5 from us",
        why_sub="The production default, at a production-grade discount.",
        cards=[
            ("gear", "Balanced, production-ready", "M5 is the default for web and app servers, APIs and mid-size databases. The 23% tier drops your production compute bill immediately."),
            ("chart", "Up to 96 vCPU pre-approved", "m5.24xlarge gives 96 vCPUs and 384 GiB. High quotas come pre-applied, so scale-out and scale-up both just work."),
            ("cart", "Zero-commitment elasticity", "Prepaid balance, per-second metering. Right-size or stop instances freely &mdash; the discount never depends on a 1&ndash;3 year term."),
        ],
        cmp_fam="M5", cmp_size="m5.2xlarge", cmp_od="$0.384", cmp_our="$0.2956", cmp_disc="23% off, always",
        faq_head="M5 questions, answered",
        faq=[
            ("How do I get discount rates on AWS M5 instances without a 3-year Savings Plan?", "CheapEC2.com provides managed AWS sub-accounts under consolidated billing, allowing you to run M5 instances at up to 23% off with pay-as-you-go balance."),
            ("Is M5 a good fit for databases?", "M5 handles small and mid-size databases comfortably. For memory-bound workloads, R5 (35% off) is the deeper-discount pick."),
            ("Do I need a credit card to use an M5 sub-account?", "No. Fund the account with USDT, crypto or local bank transfer before launching instances."),
            ("What about M5n when I need more network bandwidth?", "M5n offers up to 100 Gbps networking. Contact us for a custom M5n quote &mdash; the same prepaid, quota-ready model applies."),
        ],
        cta_h2="Launch your M5 fleet at 23% off",
        sizes=[("m5.large",2,8,"Up to 10","Up to 4,750",0.096),("m5.xlarge",4,16,"Up to 10","Up to 4,750",0.192),("m5.2xlarge",8,32,"Up to 10","Up to 4,750",0.384),("m5.4xlarge",16,64,"Up to 10","Up to 4,750",0.768),("m5.8xlarge",32,128,"Up to 10","Up to 6,800",1.536),("m5.12xlarge",48,192,"Up to 10","Up to 9,500",2.304),("m5.16xlarge",64,256,"Up to 20","Up to 13,600",3.072),("m5.24xlarge",96,384,"Up to 25","Up to 19,000",4.608)],
    ),
    dict(
        slug="c7g", disc=25, sav="sav--25",
        title="Cheap AWS C7g Instances: Save up to 25% | Graviton3 EC2 Reseller",
        og="Cheap AWS C7g Instances: Save up to 25%",
        desc="Get discounted AWS C7g (c7g.medium to c7g.16xlarge) Graviton3 compute-optimized EC2 instances at up to 25% off on-demand. Prepaid billing, high vCPU quota ready, no 1-3 year Savings Plan lock-in required.",
        h1="Discounted AWS C7g Compute-Optimized EC2 Instances",
        sub="Run CPU-heavy services on AWS C7g at <strong>25% off</strong> the official on-demand price &mdash; from <span class=\"mono\">c7g.medium</span> to <span class=\"mono\">c7g.16xlarge</span>. Prepaid billing, quotas pre-applied, and no 1&ndash;3 year Savings Plan commitment.",
        range="c7g.medium to c7g.16xlarge",
        why_head="Why buy C7g from us",
        why_sub="Graviton3 compute density with a 25% price cut.",
        cards=[
            ("gear", "Graviton3 compute density", "C7g lifts CPU-bound workloads &mdash; web clusters, media encoding, ML inference &mdash; on DDR5 memory with up to 25% better price-performance than C6g."),
            ("chart", "Quota-ready up to 64 vCPU", "c7g.16xlarge delivers 64 vCPUs and 30 Gbps networking, with quotas pre-applied across regions."),
            ("cart", "Scale without commitment", "Per-second metering from a prepaid balance; shrink or stop fleets as traffic dictates."),
        ],
        cmp_fam="C7g", cmp_size="c7g.4xlarge", cmp_od="$0.58", cmp_our="$0.4350", cmp_disc="25% off, always",
        faq_head="C7g questions, answered",
        faq=[
            ("How do I get discount rates on AWS C7g instances without a 3-year Savings Plan?", "CheapEC2.com provides managed AWS sub-accounts under consolidated billing, allowing you to run C7g instances at up to 25% off with pay-as-you-go balance."),
            ("Is C7g limited to ARM software?", "Graviton3 is Arm-based. Amazon Linux 2, Ubuntu, RHEL, SUSE and Debian are supported, plus EKS and ECS clusters."),
            ("Do I need a credit card to use a C7g sub-account?", "No. Fund the account with USDT, crypto or local bank transfer before launching instances."),
            ("How does C7g compare with C6in?", "C7g is the compute-optimized workhorse at 25% off; C6in (30% off) is for extreme network throughput. Pick by your bottleneck."),
        ],
        cta_h2="Launch your C7g fleet at 25% off",
        sizes=[("c7g.medium",1,2,"Up to 12.5","Up to 10",0.0363),("c7g.large",2,4,"Up to 12.5","Up to 10",0.0725),("c7g.xlarge",4,8,"Up to 12.5","Up to 10",0.145),("c7g.2xlarge",8,16,"Up to 15","Up to 10",0.29),("c7g.4xlarge",16,32,"Up to 15","Up to 10",0.58),("c7g.8xlarge",32,64,"Up to 15","Up to 10",1.16),("c7g.12xlarge",48,96,"Up to 22.5","Up to 15",1.74),("c7g.16xlarge",64,128,"Up to 30","Up to 20",2.32)],
    ),
    dict(
        slug="c6in", disc=30, sav="sav--30",
        title="Cheap AWS C6in Instances: Save up to 30% | High-Bandwidth EC2 Reseller",
        og="Cheap AWS C6in Instances: Save up to 30%",
        desc="Get discounted AWS C6in (c6in.large to c6in.32xlarge) network-optimized EC2 instances at up to 30% off on-demand, with up to 200 Gbps networking. Prepaid billing, high vCPU quota ready, no 1-3 year Savings Plan lock-in required.",
        h1="Discounted AWS C6in Network-Optimized EC2 Instances",
        sub="Run throughput-heavy workloads on AWS C6in at <strong>30% off</strong> the official on-demand price &mdash; from <span class=\"mono\">c6in.large</span> to <span class=\"mono\">c6in.32xlarge</span>, with up to 200 Gbps networking. Prepaid billing, quotas pre-applied, and no 1&ndash;3 year Savings Plan commitment.",
        range="c6in.large to c6in.32xlarge",
        why_head="Why buy C6in from us",
        why_sub="The bandwidth monster, at the second-deepest discount.",
        cards=[
            ("globe", "Up to 200 Gbps network", "C6in is built for proxies, firewalls, load balancers and data pipelines that burn bandwidth. Get the same ceiling at 30% less."),
            ("chart", "Quota-ready for 128 vCPU", "c6in.32xlarge packs 128 vCPUs and 256 GiB. High quotas come pre-applied, so network-heavy monsters launch without a support ticket."),
            ("cart", "Burst-scale billing", "Per-second metering from a prepaid balance &mdash; spin up extra throughput for a spike, then stop it, with zero commitment."),
        ],
        cmp_fam="C6in", cmp_size="c6in.4xlarge", cmp_od="$0.9248", cmp_our="$0.6473", cmp_disc="30% off, always",
        faq_head="C6in questions, answered",
        faq=[
            ("How do I get discount rates on AWS C6in instances without a 3-year Savings Plan?", "CheapEC2.com provides managed AWS sub-accounts under consolidated billing, allowing you to run C6in instances at up to 30% off with pay-as-you-go balance."),
            ("What workloads fit C6in best?", "Network virtual appliances, firewalls, proxies, distributed analytics and packet-heavy services. EFA is supported on 32xlarge and metal sizes."),
            ("Do I need a credit card to use a C6in sub-account?", "No. Fund the account with USDT, crypto or local bank transfer before launching instances."),
            ("Can I get deeper savings on C6in?", "30% is the family tier for every size. For volume commitments, contact us for a custom quote."),
        ],
        cta_h2="Launch your C6in fleet at 30% off",
        sizes=[("c6in.large",2,4,"Up to 25","Up to 25",0.1156),("c6in.xlarge",4,8,"Up to 30","Up to 25",0.2312),("c6in.2xlarge",8,16,"Up to 40","Up to 25",0.4624),("c6in.4xlarge",16,32,"Up to 50","Up to 25",0.9248),("c6in.8xlarge",32,64,"Up to 50","Up to 25",1.8496),("c6in.12xlarge",48,96,"Up to 75","Up to 37.5",2.7744),("c6in.16xlarge",64,128,"Up to 100","Up to 50",3.6992),("c6in.24xlarge",96,192,"Up to 150","Up to 75",5.5488),("c6in.32xlarge",128,256,"Up to 200","Up to 100",7.3984)],
    ),
    dict(
        slug="r5", disc=35, sav="sav--35",
        title="Cheap AWS R5 Instances: Save up to 35% | High-Memory EC2 Reseller",
        og="Cheap AWS R5 Instances: Save up to 35%",
        desc="Get discounted AWS R5 (r5.large to r5.24xlarge) high-memory EC2 instances at up to 35% off on-demand. Prepaid billing, high vCPU quota ready, no 1-3 year Savings Plan lock-in required.",
        h1="Discounted AWS R5 High-Memory EC2 Instances",
        sub="Run memory-hungry workloads on AWS R5 at <strong>35% off</strong> the official on-demand price &mdash; from <span class=\"mono\">r5.large</span> to <span class=\"mono\">r5.24xlarge</span>, with up to 768 GiB RAM. Prepaid billing, quotas pre-applied, and no 1&ndash;3 year Savings Plan commitment.",
        range="r5.large to r5.24xlarge",
        why_head="Why buy R5 from us",
        why_sub="Memory is the most expensive thing on AWS. We discount it the most.",
        cards=[
            ("laptop", "Deepest discount, biggest memory", "R5 carries the top-tier discount because memory is expensive on AWS. 35% off on r5.24xlarge's 768 GiB saves real money on every GB-hour."),
            ("chart", "High-memory quota unlocked", "Memory-optimized instances are quota-gated on fresh accounts. Our sub-accounts come pre-raised &mdash; launch r5.8xlarge and above immediately."),
            ("cart", "Database-scale flexibility", "Databases and caches can't pause, but with per-second metering and no term you can right-size or move memory freely."),
        ],
        cmp_fam="R5", cmp_size="r5.8xlarge", cmp_od="$2.016", cmp_our="$1.3104", cmp_disc="35% off, always",
        faq_head="R5 questions, answered",
        faq=[
            ("How do I get discount rates on AWS R5 instances without a 3-year Savings Plan?", "CheapEC2.com provides managed AWS sub-accounts under consolidated billing, allowing you to run R5 instances at up to 35% off with pay-as-you-go balance."),
            ("Which workloads need R5?", "High-performance databases, Redis and memcached, in-memory analytics and enterprise applications &mdash; memory-bound workloads where 35% off on-demand matters most."),
            ("Do I need a credit card to use an R5 sub-account?", "No. Fund the account with USDT, crypto or local bank transfer before launching instances."),
            ("Can I run production databases on R5 sub-accounts?", "Yes. Your sub-account is a fully isolated AWS account with console access &mdash; run self-managed databases or RDS-compatible stacks on R5 at 35% off."),
        ],
        cta_h2="Launch your R5 fleet at 35% off",
        sizes=[("r5.large",2,16,"Up to 10","Up to 4,750",0.126),("r5.xlarge",4,32,"Up to 10","Up to 4,750",0.252),("r5.2xlarge",8,64,"Up to 10","Up to 4,750",0.504),("r5.4xlarge",16,128,"Up to 10","Up to 4,750",1.008),("r5.8xlarge",32,256,"Up to 10","Up to 6,800",2.016),("r5.12xlarge",48,384,"Up to 10","Up to 9,500",3.024),("r5.16xlarge",64,512,"Up to 20","Up to 13,600",4.032),("r5.24xlarge",96,768,"Up to 25","Up to 19,000",6.048)],
    ),
]

def build(f):
    fam = f["slug"]
    disc = f["disc"]
    prod = f"AWS {fam.upper()} EC2 Instance Sub-Account Discount"
    price = f["cmp_our"].replace("$", "")
    url = f"https://cheapec2.com/cheap-{fam}-instance-aws-ec2/"
    faq3 = f["faq"][:3]
    rows_html = rows(f["sizes"], disc)
    cards = "\n".join(card_html(*c) for c in f["cards"])
    steps = steps_html(fam.upper(), f["range"])
    grid = link_grid(f"cheap-{fam}-instance-aws-ec2/")

    body = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{f['title']}</title>
<meta name="description" content="{f['desc']}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{f['og']}">
<meta property="og:description" content="{f['desc']}">
<meta property="og:type" content="website">
<meta name="robots" content="index, follow">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23FF9900'/%3E%3Ctext x='32' y='43' font-family='monospace' font-size='30' font-weight='700' text-anchor='middle' fill='%230A101F'%3Eec%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://miaoda.feishu.cn" crossorigin>
<link rel="stylesheet" href="https://miaoda.feishu.cn/fonts/css2?family=Space+Grotesk:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap">
<link rel="stylesheet" href="../assets/css/style.css">
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "{prod}",
  "description": "Prepaid AWS EC2 {fam.upper()} instance discount with no credit card requirement.",
  "brand": {{ "@type": "Brand", "name": "CheapEC2.com" }},
  "offers": {{
    "@type": "Offer",
    "price": "{price}",
    "priceCurrency": "USD",
    "availability": "https://schema.org/InStock",
    "url": "{url}"
  }}
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://cheapec2.com/" }},
    {{ "@type": "ListItem", "position": 2, "name": "Cheap {fam.upper()} Instances", "item": "{url}" }}
  ]
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
{faq_json(faq3)}
  ]
}}
</script>
</head>
<body>

{NAV}

<nav class="crumbs wrap" aria-label="Breadcrumb"><a href="../index.html">Home</a><span class="sep">/</span><a href="../index.html#series">Instance Series</a><span class="sep">/</span>{fam.upper()}</nav>

<header class="page-hero">
  <div class="wrap">
    <h1>{f['h1']}</h1>
    <p class="sub">{f['sub']}</p>
    <div class="badge-line">
      <span class="badge badge--green"><b>{disc}% OFF</b> vs on-demand</span>
      <span class="badge"><img src="../assets/icons/lock-yellow.png" alt="" width="15" height="15"> Prepaid &middot; no credit card</span>
      <span class="badge"><img src="../assets/icons/chart.png" alt="" width="15" height="15"> High vCPU quota ready</span>
    </div>
    <div class="hero-ctas" style="margin-top:28px">
      <a class="btn btn-primary btn-lg" href="../aws-high-quota-ec2-sub-account/">Get High-Quota {fam.upper()} Account Now</a>
    </div>
  </div>
</header>

<main>
  <section class="section" style="padding-top:16px">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow">Full {fam.upper()} price table</span>
        <h2>Every {fam.upper()} size, official price vs yours</h2>
        <p>Toggle hourly or monthly, click columns to sort. All sizes carry the same {disc}% tier discount.</p>
      </div>

      <div class="table-card">
        <div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;padding:16px 18px 0">
          <div class="switch" role="group" aria-label="Price unit" data-target="#{fam}Table">
            <button type="button" aria-pressed="true" data-unit="h">Hourly</button>
            <button type="button" aria-pressed="false" data-unit="m">Monthly</button>
          </div>
          <span class="mono muted" style="font-size:12px" data-unit-note="#{fam}Table">per hour (on-demand)</span>
        </div>
        <div class="table-scroll">
          <table class="pricing" id="{fam}Table" data-sortable>
            <colgroup>
              <col style="width:14%"><col style="width:9%"><col style="width:9%"><col style="width:13%"><col style="width:13%"><col style="width:14%"><col style="width:14%"><col style="width:14%">
            </colgroup>
            <thead>
              <tr>
                <th data-key="size">Instance</th>
                <th data-key="vcpu" data-type="num">vCPU</th>
                <th data-key="mem" data-type="num">Memory</th>
                <th data-key="net">Network</th>
                <th data-key="ebs">EBS</th>
                <th data-key="od" data-type="num">AWS On-Demand</th>
                <th data-key="our" data-type="num">Our Price</th>
                <th data-key="sav" data-type="num">Savings</th>
              </tr>
            </thead>
            <tbody>
{rows_html}
            </tbody>
          </table>
        </div>
        <p class="tbl-note">Reference AWS On-Demand prices are indicative us-east-1 Linux rates; final price confirmed at checkout. Monthly estimate uses 730 hours. Network and EBS figures are burst ceilings per AWS published specs.</p>
      </div>
    </div>
  </section>

  <section class="section section-tight">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow">Why buy {fam.upper()} from us</span>
        <h2>{f['why_head']}</h2>
        <p>{f['why_sub']}</p>
      </div>
      <div class="grid-3">
{cards}
      </div>
    </div>
  </section>

  <section class="section section-tight">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow">The comparison</span>
        <h2>CheapEC2 {fam.upper()} vs buying from AWS directly</h2>
      </div>
      <div class="table-card" style="max-width:820px;margin:0 auto">
        <div class="table-scroll">
          <table class="cmp">
            <colgroup><col style="width:32%"><col style="width:34%"><col style="width:34%"></colgroup>
            <thead><tr><th></th><th>Official AWS</th><th>CheapEC2</th></tr></thead>
            <tbody>
              <tr><td>{f['cmp_size']} hourly</td><td class="mono">{f['cmp_od']}</td><td class="mono yes">{f['cmp_our']}</td></tr>
              <tr><td>Discount</td><td>On-demand only</td><td class="yes">{f['cmp_disc']}</td></tr>
              <tr><td>Commitment</td><td>Savings Plan: 1&ndash;3 yrs</td><td class="yes">Zero</td></tr>
              <tr><td>vCPU quota</td><td>Low on new accounts</td><td class="yes">Pre-applied high</td></tr>
              <tr><td>Payment</td><td>Credit card</td><td class="yes">Prepaid balance</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-tight">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow">How it works</span>
        <h2>From order to launch in three steps</h2>
      </div>
{steps}
    </div>
  </section>

  <section class="section section-tight">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow">FAQ</span>
        <h2>{f['faq_head']}</h2>
      </div>
      <div class="faq-list">
{faq_html(f['faq'])}
      </div>
    </div>
  </section>

  <section class="section section-tight">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow">Related instances</span>
        <h2>Compare {fam.upper()} with the rest of the ladder</h2>
      </div>
      <div class="link-grid">
{grid}
      </div>
    </div>
  </section>

  <section class="section section-tight" style="padding-bottom:96px">
    <div class="wrap">
      <div class="cta-band reveal">
        <h2>{f['cta_h2']}</h2>
        <p>High-quota sub-account, prepaid balance, per-second billing &mdash; ready when you are.</p>
        <a class="btn btn-primary btn-lg" href="../aws-high-quota-ec2-sub-account/">Get High-Quota {fam.upper()} Account Now</a>
      </div>
    </div>
  </section>
</main>

{FOOTER}

<script src="../assets/js/main.js"></script>
</body>
</html>
"""
    path = os.path.join(ROOT, f"cheap-{fam}-instance-aws-ec2", "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(body)
    print("wrote", path, len(body))

for f in FAMS:
    build(f)
print("done")
